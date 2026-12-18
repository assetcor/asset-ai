"""Indicateur opérateur — échéance fiche datée vague 1 (lecture seule)."""

from __future__ import annotations

from pathlib import Path

from asset_ia.contracts import validate
from asset_ia.product.pilot_e15_status import dated_fiche_status
from asset_ia.product.pilot_vague1_priorities import vague1_priorities_payload

OPERATOR_DOC = "docs/produit/vague1-dated-expiry-operateur.md"


def expiry_severity(dated: dict) -> str:
    if dated.get("expires_on") is None:
        return "missing"
    if dated.get("expires_on_past_due"):
        return "past_due"
    if dated.get("expires_on_alert"):
        return "alert"
    return "ok"


def _checklist_for_severity(severity: str) -> list[str]:
    if severity == "missing":
        return [
            "Renseigner dated_parametre_ipch.json (expires_on source primaire, source, recorded_at).",
            "Rebuild pilote et post_dated_verify ; pas d'invention de date par l'agent.",
        ]
    if severity == "past_due":
        return [
            "Relire la source primaire : la date expires_on est dépassée.",
            "Décision produit : renouveler (nouvelle date + recorded_at) ou retirer la fiche candidate.",
            "Si nouvelle date : mise à jour JSON produit, rebuild, SCREEN_DIGESTS si empreintes changent.",
            "Hors journal E-15 à six (fiche candidate, pas under_review).",
        ]
    if severity == "alert":
        return [
            "Vérifier la source primaire avant la date expires_on courante.",
            "Préparer renouvellement expires_on si la source publie une prolongation.",
            "KC-06 atteint sur dépôt ne remplace pas la surveillance d'expiration produit.",
        ]
    return [
        "Surveillance passive : relancer pilot_vague1_priorities.py ou ce hint périodiquement.",
    ]


def dated_expiry_hint_payload(corpus_root: Path) -> dict:
    dated = vague1_priorities_payload(corpus_root)["dated"]
    status = dated_fiche_status()
    severity = expiry_severity(dated)
    payload = {
        "canonical_key": dated["canonical_key"],
        "operator_doc": OPERATOR_DOC,
        "dated_import_ready": status["import_ready"],
        "kc06_ready": dated.get("kc06_ready", False),
        "expires_on": dated.get("expires_on"),
        "recorded_at": dated.get("recorded_at"),
        "days_until_expires_on": dated.get("days_until_expires_on"),
        "severity": severity,
        "operator_checklist": _checklist_for_severity(severity),
    }
    validate("pilot_vague1_dated_expiry_hint.v1.json", payload)
    return payload