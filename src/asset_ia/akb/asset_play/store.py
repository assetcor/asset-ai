"""Dépôt immuable des rapports. Module 1, T1–T3. Création seule, empreinte, idempotence."""

from __future__ import annotations

import json
from copy import deepcopy
from pathlib import Path
from typing import Dict

from asset_ia.akb.asset_play.backlog import Backlog
from asset_ia.akb.asset_play.report import i17_gap, validate_report
from asset_ia.akb.asset_play.search import ResultIndex
from asset_ia.errors import OUT_OF_DOMAIN, AssetError
from asset_ia.governance.hashing import fingerprint
from asset_ia.values import freeze, reject_floats


class AssetPlayArchive:
    def __init__(self) -> None:
        self.by_hash: Dict[str, dict] = {}
        self.by_id: Dict[str, dict] = {}
        self.renders: Dict[str, dict] = {}
        self.index = ResultIndex()
        self.backlog = Backlog()

    def store_render(self, report_id: str, render: dict) -> dict:
        stored = dict(render)
        stored["report_id"] = report_id
        fmt = str(stored.get("format") or "texte")
        self.renders[f"{report_id}:{fmt}"] = stored
        return dict(stored)

    def deposit(self, report: dict) -> dict:
        payload = deepcopy(report)
        payload.pop("hash", None)
        reject_floats(payload, "ap_report")
        validate_report(payload)
        frozen = freeze(payload)
        digest = fingerprint(frozen)
        existing = self.by_hash.get(digest)
        if existing is not None:
            return deepcopy(existing)
        current = self.by_id.get(frozen["report_id"])
        if current is not None:
            if current["status"] == "publie":
                raise AssetError(
                    OUT_OF_DOMAIN,
                    "rapport publié immuable : déposer une nouvelle version",
                )
            raise AssetError(
                OUT_OF_DOMAIN,
                "même report_id, contenu différent : nouvelle version exigée",
            )
        stored = dict(frozen)
        stored["hash"] = digest
        stored["i17"] = i17_gap(payload)
        self.by_hash[digest] = stored
        self.by_id[stored["report_id"]] = stored
        self.index.index_report(stored)
        return deepcopy(stored)


class FileArchive(AssetPlayArchive):
    """Dépôt local. Les fichiers portent l'empreinte ; pas de données de joueurs."""

    def __init__(self, root: Path) -> None:
        super().__init__()
        self.root = root
        self.root.mkdir(parents=True, exist_ok=True)
        self.backlog = Backlog(self.root / "backlog")
        for path in sorted(self.root.glob("apr-*.json")):
            payload = json.loads(path.read_text(encoding="utf-8"))
            self.by_hash[payload["hash"]] = payload
            self.by_id[payload["report_id"]] = payload
            self.index.index_report(payload)

    def deposit(self, report: dict) -> dict:
        stored = super().deposit(report)
        path = self.root / f"{stored['report_id']}.json"
        path.write_text(json.dumps(stored, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        return stored

    def store_render(self, report_id: str, render: dict) -> dict:
        stored = super().store_render(report_id, render)
        suffix = stored.get("format", "texte")
        path = self.root / f"{report_id}.{suffix}"
        path.write_text(str(stored.get("content") or ""), encoding="utf-8")
        return stored
