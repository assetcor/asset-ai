"""Revue du brouillon IPCH. L'humain a statué. Aucune fiche n'est validée."""

from __future__ import annotations

from asset_ia.akb.knowledge.vocab import CHECKLIST_KEYS
from asset_ia.errors import PRECONDITION_FAILED, AssetError
from asset_ia.product.hicp_sd import file_sha256

REVIEWED_ON = "2026-11-25"
PUBLICATION = "interne_brouillon"
SUCCESSOR_DECISIONS = (
    "citations_hors_serie",
    "base_2025_signalee_serie_i15",
    "document_interne_absent",
    "v2_ne_remplace_pas_le_tableau",
)


def consign_review(decisions: dict) -> dict:
    validated = decisions.get("fiches_validated")
    if validated:
        raise AssetError(PRECONDITION_FAILED, "aucune fiche n'est validée par cette revue")
    required = (
        "months_and_scope",
        "gaps_without_correction",
        "aggregate_labels",
        "internal_draft_not_publishable",
    )
    for key in required:
        if decisions.get(key) != "oui":
            raise AssetError(PRECONDITION_FAILED, f"décision absente : {key}")
    return {
        "reviewed_on": REVIEWED_ON,
        "actor": "humain",
        "publication": PUBLICATION,
        "publishable": False,
        "fiches_validated": [],
        "fiches_status": "candidate",
        "decisions": {key: "oui" for key in required},
        "checklist": {key: False for key in CHECKLIST_KEYS},
        "notes": {
            "months_and_scope": "EA20 jusqu'en 2025-12, EA21 depuis 2026-01 ; ECOICOP v2",
            "gaps_without_correction": (
                "2 révisions de millésime (CSV téléchargé = courant, transcription = ancien) ; "
                "2 arrondis, tolérance 0,01 par composante"
            ),
            "aggregate_labels": (
                "biens hors énergie (alimentation, alcool, tabac + biens industriels hors énergie) ; "
                "contribution des composantes non énergétiques"
            ),
            "internal_draft_not_publishable": "brouillon interne non publiable",
        },
    }


def consign_successor_review(decisions: dict) -> dict:
    validated = decisions.get("fiches_validated")
    if validated:
        raise AssetError(PRECONDITION_FAILED, "aucune fiche n'est validée par cette revue")
    for key in SUCCESSOR_DECISIONS:
        if decisions.get(key) != "oui":
            raise AssetError(PRECONDITION_FAILED, f"décision absente : {key}")
    return {
        "reviewed_on": REVIEWED_ON,
        "actor": "humain",
        "publication": PUBLICATION,
        "publishable": False,
        "reviewed": True,
        "fiches_validated": [],
        "fiches_status": "candidate",
        "decisions": {key: "oui" for key in SUCCESSOR_DECISIONS},
        "checklist": {key: False for key in CHECKLIST_KEYS},
        "notes": {
            "citations_hors_serie": "37 citations hors série ; octobre 2026 exclu",
            "base_2025_signalee_serie_i15": "base 2025=100 signalée ; série déposée I15 inchangée",
            "document_interne_absent": "dossier interne vide",
            "v2_ne_remplace_pas_le_tableau": "le tableau archivé reste celui de la v1",
        },
    }


def prepare_successor_dossier(note: dict) -> dict:
    if note.get("version") != 2 or note.get("publishable") is not False:
        raise AssetError(PRECONDITION_FAILED, "dossier d'un brouillon v2 non publiable exigé")
    if note.get("review", {}).get("human_decisions_on") is not None:
        raise AssetError(PRECONDITION_FAILED, "cette version n'est pas encore relue")
    if note.get("review", {}).get("fiches_validated"):
        raise AssetError(PRECONDITION_FAILED, "aucune fiche n'est validée")
    if note.get("october_2026", {}).get("status") != "absent":
        raise AssetError(PRECONDITION_FAILED, "octobre 2026 reste exclu")
    if not note.get("citations"):
        raise AssetError(PRECONDITION_FAILED, "citation obligatoire")
    return {
        "publication": PUBLICATION,
        "publishable": False,
        "reviewed": False,
        "actor": None,
        "predecessor": note["predecessor"],
        "predecessor_markdown_sha256": note["predecessor_markdown_sha256"],
        "fiches_validated": [],
        "fiches_status": "candidate",
        "decisions_required": list(SUCCESSOR_DECISIONS),
        "decisions": {key: None for key in SUCCESSOR_DECISIONS},
        "checklist": {key: False for key in CHECKLIST_KEYS},
    }


def render_successor_dossier(dossier: dict) -> str:
    if dossier.get("reviewed") is not False or dossier.get("publishable") is not False:
        raise AssetError(PRECONDITION_FAILED, "dossier non relu exigé")
    if dossier.get("fiches_validated"):
        raise AssetError(PRECONDITION_FAILED, "aucune fiche n'est validée")
    if any(value is not None for value in dossier["decisions"].values()):
        raise AssetError(PRECONDITION_FAILED, "l'agent ne statue pas")
    lines = [
        "# Dossier de revue — brouillon v2 (non relu)",
        "",
        "Le tableau archivé ne change pas. Aucune fiche n'est proposée à la validation.",
        "",
        "Prédécesseur : " + dossier["predecessor"],
        "Empreinte : " + dossier["predecessor_markdown_sha256"],
        "",
        "Décisions ouvertes :",
        "",
    ]
    for key in dossier["decisions_required"]:
        lines.append(f"- {key} :")
    lines.extend(
        [
            "",
            "Checklist Core Knowledge : non cochée.",
            "",
        ]
    )
    return "\n".join(lines)


def archive_note(*, markdown: bytes, payload: bytes, review: dict) -> dict:
    if review.get("publishable") is not False or review.get("fiches_validated"):
        raise AssetError(PRECONDITION_FAILED, "archive d'un brouillon non publiable exigée")
    if review.get("publication") != PUBLICATION:
        raise AssetError(PRECONDITION_FAILED, "publication interne_brouillon exigée")
    return {
        "publication": PUBLICATION,
        "publishable": False,
        "reviewed_on": review["reviewed_on"],
        "markdown_sha256": file_sha256(markdown),
        "json_sha256": file_sha256(payload),
        "fiches_validated": [],
    }


def assert_archive(archive: dict, *, markdown: bytes, payload: bytes) -> None:
    if file_sha256(markdown) != archive["markdown_sha256"]:
        raise AssetError(PRECONDITION_FAILED, "brouillon markdown altéré")
    if file_sha256(payload) != archive["json_sha256"]:
        raise AssetError(PRECONDITION_FAILED, "brouillon json altéré")
    if archive.get("publishable") is not False or archive.get("fiches_validated"):
        raise AssetError(PRECONDITION_FAILED, "archive non publiable exigée")
