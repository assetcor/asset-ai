"""Index des résultats AAI. Module 1, étape 6. Chiffres par filtres, jamais par sémantique."""

from __future__ import annotations

import re
import unicodedata
from datetime import date
from typing import Dict, List, Optional, Tuple

from asset_ia.akb.asset_play.mapper import _parse_utc
from asset_ia.akb.asset_play.render import LEVEL_LABELS
from asset_ia.clock import PARIS
from asset_ia.errors import AMBIGUOUS_INPUT, INPUT_INVALID, AssetError

MONTHS = {
    "janvier": 1,
    "fevrier": 2,
    "mars": 3,
    "avril": 4,
    "mai": 5,
    "juin": 6,
    "juillet": 7,
    "aout": 8,
    "septembre": 9,
    "octobre": 10,
    "novembre": 11,
    "decembre": 12,
}

# Vocabulaire fermé : une phrase connue → clé + champ JSON. Pas de modèle.
ROUTES: Tuple[Tuple[Tuple[str, ...], str, str], ...] = (
    (("mediane", "trades", "sujet"), "trades_par_sujet", "median"),
    (("moyenne", "trades", "sujet"), "trades_par_sujet", "mean"),
    (("maximum", "trades", "sujet"), "trades_par_sujet", "max"),
)

_DATE_WORDS = "|".join(MONTHS)
_DATE_FR = re.compile(
    rf"\b(\d{{1,2}})\s+({_DATE_WORDS})(?:\s+(\d{{4}}))?\b"
)
_DATE_ISO = re.compile(r"\b(\d{4})-(\d{2})-(\d{2})\b")


def _fold(text: str) -> str:
    nfkd = unicodedata.normalize("NFD", text.casefold())
    return "".join(ch for ch in nfkd if unicodedata.category(ch) != "Mn")


def _copy_date(taken_at: str) -> str:
    return _parse_utc(taken_at).astimezone(PARIS).date().isoformat()


def parse_query(query: str) -> dict:
    if not query or not str(query).strip():
        raise AssetError(INPUT_INVALID, "requête vide")
    folded = _fold(query)
    iso = _DATE_ISO.search(folded)
    french = _DATE_FR.search(folded)
    copy_date: Optional[str] = None
    month_day: Optional[Tuple[int, int]] = None
    if iso:
        copy_date = date(int(iso.group(1)), int(iso.group(2)), int(iso.group(3))).isoformat()
    elif french:
        day = int(french.group(1))
        month = MONTHS[french.group(2)]
        year = french.group(3)
        if year:
            copy_date = date(int(year), month, day).isoformat()
        else:
            month_day = (month, day)
    if copy_date is None and month_day is None:
        raise AssetError(INPUT_INVALID, "date de copie absente de la requête")
    matched = [
        (key, field)
        for tokens, key, field in ROUTES
        if all(token in folded for token in tokens)
    ]
    if len(matched) > 1:
        raise AssetError(AMBIGUOUS_INPUT, "plusieurs métriques correspondent à la requête")
    if not matched:
        if "mediane" in folded or "moyenne" in folded or "maximum" in folded:
            raise AssetError(AMBIGUOUS_INPUT, "médiane sans clé de résultat")
        raise AssetError(INPUT_INVALID, "requête hors du vocabulaire d'index")
    key, field = matched[0]
    return {"key": key, "field": field, "copy_date": copy_date, "month_day": month_day}


class ResultIndex:
    """Index dérivé du JSON déposé. Régénérable. Pas d'embeddings."""

    def __init__(self) -> None:
        self.rows: List[dict] = []

    def add_row(self, row: dict) -> None:
        self.rows.append(dict(row))

    def index_report(self, report: dict) -> None:
        report_id = report["report_id"]
        self.rows = [row for row in self.rows if row["report_id"] != report_id]
        snap = report["snapshot"]
        copy_date = _copy_date(snap["taken_at"])
        simulated = bool(snap.get("simulated"))
        for item in report["results"]:
            self.rows.append(
                {
                    "report_id": report_id,
                    "kind": report["kind"],
                    "snapshot_id": snap["snapshot_id"],
                    "copy_date": copy_date,
                    "simulated": simulated,
                    "key": item["key"],
                    "level": item["level"],
                    "unit": item["unit"],
                    "n": item["n"],
                    "value": item.get("value"),
                    "statement": item["statement"],
                    "reason": item.get("reason"),
                    "allowed_reading": item["allowed_reading"],
                    "forbidden_reading": item["forbidden_reading"],
                }
            )

    def filter_results(
        self,
        *,
        key: Optional[str] = None,
        level: Optional[str] = None,
        copy_date: Optional[str] = None,
        month_day: Optional[Tuple[int, int]] = None,
    ) -> List[dict]:
        found: List[dict] = []
        for row in self.rows:
            if key is not None and row["key"] != key:
                continue
            if level is not None and row["level"] != level:
                continue
            if copy_date is not None and row["copy_date"] != copy_date:
                continue
            if month_day is not None:
                parsed = date.fromisoformat(row["copy_date"])
                if (parsed.month, parsed.day) != month_day:
                    continue
            found.append(dict(row))
        return found

    def search(self, query: str) -> dict:
        parsed = parse_query(query)
        rows = self.filter_results(
            key=parsed["key"],
            copy_date=parsed["copy_date"],
            month_day=parsed["month_day"],
        )
        by_report: Dict[str, dict] = {}
        for row in rows:
            by_report[row["report_id"]] = row
        if not by_report:
            raise AssetError(INPUT_INVALID, "aucun résultat indexé pour cette requête")
        if len(by_report) > 1:
            raise AssetError(AMBIGUOUS_INPUT, "plusieurs rapports pour cette date")
        row = next(iter(by_report.values()))
        payload = row.get("value")
        field = parsed["field"]
        if not isinstance(payload, dict) or field not in payload:
            raise AssetError(INPUT_INVALID, f"{row['key']} sans champ {field}")
        level = row["level"]
        label = LEVEL_LABELS.get(level)
        if label is None:
            raise AssetError(INPUT_INVALID, f"niveau inconnu : {level}")
        return {
            "query": query,
            "key": row["key"],
            "field": field,
            "value": payload[field],
            "level": level,
            "level_label": label,
            "n": row["n"],
            "unit": row["unit"],
            "statement": row["statement"],
            "allowed_reading": row["allowed_reading"],
            "forbidden_reading": row["forbidden_reading"],
            "report_id": row["report_id"],
            "snapshot_id": row["snapshot_id"],
            "kind": row["kind"],
            "copy_date": row["copy_date"],
            "simulated": row["simulated"],
        }
