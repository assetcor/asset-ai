"""Contrôles d'entrée AKB. Module 1, S3.5. ADR-0009 : bloquer, ne pas avertir."""

from __future__ import annotations

from typing import List, Optional

from asset_ia.akb.asset_play.mapper import _parse_utc, reject_player_keys
from asset_ia.akb.asset_play.report import validate_report
from asset_ia.clock import PARIS
from asset_ia.errors import PRECONDITION_FAILED, AssetError


def admit_report(report: dict, render_text: Optional[str] = None, archive=None) -> List[str]:
    validate_report(report)
    taken = _parse_utc(report["snapshot"]["taken_at"])
    created = _parse_utc(report["created_at"])
    if taken > created:
        raise AssetError(PRECONDITION_FAILED, "CK-08 : copie postérieure à la création du rapport")
    if report.get("sent_at"):
        sent = _parse_utc(report["sent_at"])
        if taken >= sent:
            raise AssetError(PRECONDITION_FAILED, "T12 : copie postérieure à l'envoi")
    if render_text is not None:
        _text_matches_json(report, render_text)
    if archive is None:
        return []
    return _reference_warnings(report, archive)


def admit_play_snapshot(
    payload: dict,
    *,
    sent_at: str,
    render_text: str,
) -> None:
    reject_player_keys(payload)
    figures = payload.get("figures") or {}
    windows = payload.get("cohort_window_trades")
    trades = figures.get("market_trades")
    if not isinstance(windows, list) or trades is None:
        raise AssetError(PRECONDITION_FAILED, "T8 : fenêtres ou total absents")
    total = 0
    for item in windows:
        if not isinstance(item, int) or isinstance(item, bool):
            raise AssetError(PRECONDITION_FAILED, "T8 : fenêtre non entière")
        total += item
    if total != trades:
        raise AssetError(PRECONDITION_FAILED, "T8 : somme des fenêtres différente du total")
    taken = _parse_utc(payload.get("copy_finished_at"))
    sent = _parse_utc(sent_at)
    if taken >= sent:
        raise AssetError(PRECONDITION_FAILED, "T12 : copie postérieure à l'envoi")
    if str(trades) not in render_text:
        raise AssetError(PRECONDITION_FAILED, "CK-09 / T11 : le texte ne reprend pas le total du JSON")


def _copy_date(report: dict) -> str:
    return _parse_utc(report["snapshot"]["taken_at"]).astimezone(PARIS).date().isoformat()


def _reference_warnings(report: dict, archive) -> List[str]:
    if report.get("kind") != "publie":
        return []
    ref_id = report.get("reference_report_id")
    published = [
        item for item in archive.by_id.values() if item.get("kind") == "publie"
    ]
    if not ref_id:
        if not published:
            return ["T4 : premier rapport publié sans référence"]
        raise AssetError(PRECONDITION_FAILED, "CK-07 / T4 : rapport de référence obligatoire")
    reference = archive.by_id.get(ref_id)
    if reference is None:
        raise AssetError(PRECONDITION_FAILED, "CK-07 : rapport de référence absent")
    if reference.get("kind") != "publie":
        raise AssetError(PRECONDITION_FAILED, "CK-07 : la référence doit être un rapport publié")
    if _copy_date(reference) >= _copy_date(report):
        raise AssetError(PRECONDITION_FAILED, "CK-07 : la référence n'est pas un jour antérieur")
    return []


def _text_matches_json(report: dict, render_text: str) -> None:
    trades = report["snapshot"]["trades"]
    if str(trades) not in render_text:
        raise AssetError(
            PRECONDITION_FAILED,
            "CK-09 / T11 : le texte ne reprend pas le total du JSON",
        )
    volume = None
    for item in report["results"]:
        if item["key"] == "volume":
            volume = item.get("value") or {}
            break
    if volume and "buys" in volume and str(volume["buys"]) not in render_text:
        raise AssetError(
            PRECONDITION_FAILED,
            "CK-09 / T11 : le texte ne reprend pas les achats du JSON",
        )
