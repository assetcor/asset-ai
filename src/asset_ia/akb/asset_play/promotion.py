"""Porte de promotion. Module 1, étape 9. Un agent propose ; un humain valide."""

from __future__ import annotations

from typing import List, Optional

from asset_ia.akb.asset_play.compare import protocol_diffs, reports_for_comparison
from asset_ia.akb.asset_play.render import LEVEL_LABELS
from asset_ia.akb.asset_play.store import AssetPlayArchive
from asset_ia.errors import INPUT_INVALID, PRECONDITION_FAILED, AssetError

# P-08 propose 4 rapports ; non décidé. « Plusieurs » = au moins deux publiés, même protocole.
MIN_PUBLISHED_SERIES = 2
FORBIDDEN_STATUSES = frozenset({"Validated", "Contested", "Deprecated", "connaissance_generale"})


def _result(report: dict, key: str) -> dict:
    for item in report["results"]:
        if item["key"] == key:
            return item
    raise AssetError(INPUT_INVALID, f"résultat absent : {key}")


def _same_protocol_published(archive: AssetPlayArchive, report: dict) -> List[dict]:
    found = []
    for item in reports_for_comparison(archive):
        if not protocol_diffs(report, item):
            found.append(item)
    return found


def promotion_eligibility(archive: AssetPlayArchive, report_id: str, key: str) -> dict:
    report = archive.by_id.get(report_id)
    if report is None:
        raise AssetError(INPUT_INVALID, "rapport absent de l'archive")
    item = _result(report, key)
    threshold = report["protocol"]["publish_threshold_subjects"]
    series = _same_protocol_published(archive, report)
    missing = []
    if report.get("kind") != "publie":
        missing.append({"code": "essai", "detail": "un essai est exclu de la promotion"})
    if item["level"] == "non_etabli":
        missing.append({"code": "non_etabli", "detail": "un Non établi n'est jamais promu"})
    if item["n"] < threshold:
        missing.append(
            {
                "code": "effectif",
                "detail": f"effectif {item['n']} < {threshold}",
                "actual": item["n"],
                "required": threshold,
            }
        )
    if len(series) < MIN_PUBLISHED_SERIES:
        missing.append(
            {
                "code": "rapports_successifs",
                "detail": f"{len(series)} rapport(s) publié(s) de même protocole, plusieurs exigés",
                "actual": len(series),
            }
        )
    level = item["level"]
    label = LEVEL_LABELS.get(level)
    if label is None:
        raise AssetError(INPUT_INVALID, f"niveau inconnu : {level}")
    return {
        "eligible": not missing,
        "report_id": report_id,
        "snapshot_id": report["snapshot"]["snapshot_id"],
        "key": key,
        "level": level,
        "level_label": label,
        "n": item["n"],
        "required_n": threshold,
        "statement": item["statement"],
        "allowed_reading": item["allowed_reading"],
        "forbidden_reading": item["forbidden_reading"],
        "simulated": bool(report["snapshot"].get("simulated")),
        "kind": report["kind"],
        "missing": missing,
        "knowledge_status": None,
    }


def eligible_candidates(archive: AssetPlayArchive) -> List[dict]:
    found = []
    for report in reports_for_comparison(archive):
        for item in report["results"]:
            gate = promotion_eligibility(archive, report["report_id"], item["key"])
            if gate["eligible"]:
                found.append(gate)
    return found


def propose_candidate(
    archive: AssetPlayArchive,
    report_id: str,
    key: str,
    *,
    knowledge_status: Optional[str] = None,
) -> dict:
    if knowledge_status in FORBIDDEN_STATUSES:
        raise AssetError(
            PRECONDITION_FAILED,
            "un agent propose ; un humain valide ; pas de connaissance générale en V1",
        )
    gate = promotion_eligibility(archive, report_id, key)
    if not gate["eligible"]:
        parts = [item["detail"] if item.get("detail") else item["code"] for item in gate["missing"]]
        raise AssetError(PRECONDITION_FAILED, "T7 : promotion refusée : " + ", ".join(parts))
    raise AssetError(
        PRECONDITION_FAILED,
        "un agent propose ; un humain valide : aucune Candidate n'est écrite automatiquement",
    )
