"""Registre à collecter. Module 1, étape 8. Rien n'est reconstitué par déduction."""

from __future__ import annotations

import json
from copy import deepcopy
from pathlib import Path
from typing import Dict, List, Optional, Tuple

from asset_ia.akb.asset_play.mapper import _parse_utc, reject_player_keys
from asset_ia.errors import INPUT_INVALID, PRECONDITION_FAILED, AssetError
from asset_ia.governance.hashing import fingerprint
from asset_ia.values import freeze, reject_floats

CATALOG: Tuple[dict, ...] = (
    {
        "backlog_id": "cours_avant_decision",
        "item": "Cours avant chaque décision ; historique avant juillet",
        "needed_for": "reactions,signal_bitcoin",
        "status": "ouvert",
        "capture": True,
    },
    {
        "backlog_id": "cours_positions_ouvertes",
        "item": "Cours des positions non vendues",
        "needed_for": "gains_realisables",
        "status": "ouvert",
        "capture": True,
    },
    {
        "backlog_id": "lignes_cash_par_decision",
        "item": "Lignes et cash par décision, pas seulement l'instantané",
        "needed_for": "risque",
        "status": "ouvert",
        "capture": True,
    },
    {
        "backlog_id": "rang_date",
        "item": "Rang daté (vintage)",
        "needed_for": "rang",
        "status": "ouvert",
        "capture": True,
    },
    {
        "backlog_id": "recompenses",
        "item": "Récompenses datées",
        "needed_for": "evenements_jeu",
        "status": "ouvert",
        "capture": True,
    },
    {
        "backlog_id": "defis",
        "item": "Défis datés",
        "needed_for": "evenements_jeu",
        "status": "ouvert",
        "capture": True,
    },
    {
        "backlog_id": "effectif_30_sujets",
        "item": "Effectif d'au moins 30 sujets pour une médiane collective",
        "needed_for": "medianes_collectives",
        "status": "ouvert",
        "capture": False,
    },
    {
        "backlog_id": "cadence_hebdomadaire",
        "item": "Deux rapports publiés à une semaine d'intervalle",
        "needed_for": "deplacement_hebdo",
        "status": "ouvert",
        "capture": False,
    },
)

RESULT_ITEMS: Dict[str, Tuple[str, ...]] = {
    "gains_realisables": ("cours_positions_ouvertes",),
    "reactions": ("cours_avant_decision",),
    "risque": ("lignes_cash_par_decision",),
    "rang": ("rang_date",),
    "signal_bitcoin": ("cours_avant_decision",),
    "medianes_collectives": ("effectif_30_sujets",),
    "deplacement_hebdo": ("cadence_hebdomadaire",),
}

FORBIDDEN_SOURCES = frozenset(
    {"snapshot", "copie", "instantane", "last_book", "reconstitue", "ap_report"}
)

_BY_ID = {item["backlog_id"]: item for item in CATALOG}


def items_for_result(key: str) -> Tuple[dict, ...]:
    ids = RESULT_ITEMS.get(key) or ()
    return tuple(dict(_BY_ID[item_id]) for item_id in ids)


def results_lacking(report: dict) -> List[dict]:
    rows = []
    for item in report["results"]:
        if item["level"] != "non_etabli":
            continue
        needed = items_for_result(item["key"])
        if not needed:
            raise AssetError(
                INPUT_INVALID,
                f"CK-04 : {item['key']} non établi sans élément à collecter",
            )
        rows.append(
            {
                "key": item["key"],
                "reason": item.get("reason"),
                "backlog_id": needed[0]["backlog_id"],
                "item": needed[0]["item"],
                "n": item["n"],
                "level": item["level"],
            }
        )
    return rows


class Backlog:
    def __init__(self, root: Optional[Path] = None) -> None:
        self.root = root
        self.items: Dict[str, dict] = {
            item["backlog_id"]: deepcopy(item) for item in CATALOG
        }
        self.captures: Dict[str, dict] = {}
        if root is not None:
            self.root.mkdir(parents=True, exist_ok=True)
            self._load()

    def captures_by_item(self) -> Dict[str, List[dict]]:
        grouped: Dict[str, List[dict]] = {}
        for stored in self.captures.values():
            grouped.setdefault(stored["backlog_id"], []).append(dict(stored))
        return grouped

    def record_capture(self, payload: dict) -> dict:
        backlog_id = payload.get("backlog_id")
        item = self.items.get(backlog_id)
        if item is None:
            raise AssetError(INPUT_INVALID, f"élément à collecter inconnu : {backlog_id}")
        if not item["capture"]:
            raise AssetError(
                PRECONDITION_FAILED,
                f"{backlog_id} n'est pas une capture datée",
            )
        observed = payload.get("observed_at")
        if not observed:
            raise AssetError(INPUT_INVALID, "capture sans observed_at")
        observed_at = _parse_utc(observed).strftime("%Y-%m-%dT%H:%M:%SZ")
        source = str(payload.get("source") or "").strip()
        if not source:
            raise AssetError(INPUT_INVALID, "capture sans source")
        if source.lower() in FORBIDDEN_SOURCES:
            raise AssetError(
                PRECONDITION_FAILED,
                "AP-05 : la copie ou l'instantané ne reconstitue pas l'historique",
            )
        body = payload.get("payload")
        if not isinstance(body, dict):
            raise AssetError(INPUT_INVALID, "payload de capture obligatoire")
        reject_player_keys(body, "capture.payload")
        reject_floats(body, "capture.payload")
        recorded = {
            "backlog_id": backlog_id,
            "observed_at": observed_at,
            "source": source,
            "payload": deepcopy(body),
        }
        digest = fingerprint(freeze(recorded))
        existing = self.captures.get(digest)
        if existing is not None:
            return deepcopy(existing)
        recorded["hash"] = digest
        self.captures[digest] = recorded
        item["status"] = "en_cours"
        self._save()
        return deepcopy(recorded)

    def persist(self) -> None:
        self._save()

    def _load(self) -> None:
        if self.root is None:
            return
        catalog_path = self.root / "items.json"
        if catalog_path.exists():
            loaded = json.loads(catalog_path.read_text(encoding="utf-8"))
            for item in loaded:
                current = self.items.get(item["backlog_id"])
                if current is not None and item.get("status") in {"ouvert", "en_cours", "clos"}:
                    current["status"] = item["status"]
        for path in sorted((self.root / "captures").glob("*.json")) if (self.root / "captures").exists() else []:
            stored = json.loads(path.read_text(encoding="utf-8"))
            self.captures[stored["hash"]] = stored

    def _save(self) -> None:
        if self.root is None:
            return
        self.root.mkdir(parents=True, exist_ok=True)
        (self.root / "captures").mkdir(parents=True, exist_ok=True)
        (self.root / "items.json").write_text(
            json.dumps(list(self.items.values()), ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )
        for stored in self.captures.values():
            path = self.root / "captures" / f"{stored['hash']}.json"
            path.write_text(json.dumps(stored, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
