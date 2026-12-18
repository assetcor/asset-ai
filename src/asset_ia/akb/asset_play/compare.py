"""Références et comparaisons. Module 1, étape 7. Essais exclus. Jamais « le dernier »."""

from __future__ import annotations

from decimal import Decimal, InvalidOperation
from typing import List

from asset_ia.akb.asset_play.mapper import _parse_utc
from asset_ia.akb.asset_play.store import AssetPlayArchive
from asset_ia.clock import PARIS
from asset_ia.errors import AMBIGUOUS_INPUT, INPUT_INVALID, PRECONDITION_FAILED, AssetError

PROTOCOL_FIELDS = (
    "windows_days",
    "after_lot_days",
    "publish_threshold_subjects",
    "round_trip_hours",
    "quantile",
    "tie_rule",
)


def _copy_date(report: dict) -> str:
    return _parse_utc(report["snapshot"]["taken_at"]).astimezone(PARIS).date().isoformat()


def reports_for_comparison(archive: AssetPlayArchive) -> List[dict]:
    found = [
        dict(item)
        for item in archive.by_id.values()
        if item.get("kind") == "publie"
    ]
    found.sort(key=lambda item: (_copy_date(item), item["report_id"]))
    return found


def protocol_diffs(left: dict, right: dict) -> List[str]:
    diffs = []
    if left.get("protocol_id") != right.get("protocol_id"):
        diffs.append("protocol_id")
    for field in PROTOCOL_FIELDS:
        if left["protocol"].get(field) != right["protocol"].get(field):
            diffs.append(field)
    return diffs


def _as_decimal(value: object):
    if isinstance(value, bool) or value is None:
        return None
    if isinstance(value, Decimal):
        return value
    if isinstance(value, int):
        return Decimal(value)
    if isinstance(value, str):
        try:
            return Decimal(value)
        except InvalidOperation:
            return None
    return None


def _result_map(report: dict) -> dict:
    return {item["key"]: item for item in report["results"]}


def compare_reports(archive: AssetPlayArchive, from_id: str, to_id: str) -> dict:
    if from_id == to_id:
        raise AssetError(INPUT_INVALID, "une comparaison exige deux rapports distincts")
    left = archive.by_id.get(from_id)
    right = archive.by_id.get(to_id)
    if left is None or right is None:
        raise AssetError(INPUT_INVALID, "rapport absent de l'archive")
    if left.get("kind") != "publie" or right.get("kind") != "publie":
        raise AssetError(PRECONDITION_FAILED, "T5 : un essai est exclu des comparaisons")
    diffs = protocol_diffs(left, right)
    if diffs:
        raise AssetError(
            AMBIGUOUS_INPUT,
            "CK-11 : protocoles différents : " + ", ".join(diffs),
        )
    deltas = []
    right_results = _result_map(right)
    for item in left["results"]:
        other = right_results.get(item["key"])
        if other is None:
            continue
        payload = item.get("value")
        other_value = other.get("value")
        if not isinstance(payload, dict) or not isinstance(other_value, dict):
            continue
        for field in payload:
            if field not in other_value:
                continue
            from_value = _as_decimal(payload[field])
            to_value = _as_decimal(other_value[field])
            if from_value is None or to_value is None:
                continue
            delta = to_value - from_value
            deltas.append(
                {
                    "key": item["key"],
                    "field": field,
                    "from_value": payload[field],
                    "to_value": other_value[field],
                    "delta": int(delta) if delta == delta.to_integral_value() else format(delta, "f"),
                    "level_from": item["level"],
                    "level_to": other["level"],
                    "n_from": item["n"],
                    "n_to": other["n"],
                }
            )
    return {
        "from_id": from_id,
        "to_id": to_id,
        "protocol_id": left.get("protocol_id"),
        "simulated": bool(left["snapshot"].get("simulated")) and bool(right["snapshot"].get("simulated")),
        "deltas": deltas,
    }
