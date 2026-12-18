"""Version suivante du brouillon. Elle cite ; elle ne recalcule pas la série."""

from __future__ import annotations

from typing import Optional

from asset_ia.errors import INPUT_INVALID, OUT_OF_DOMAIN, AssetError
from asset_ia.product.hicp_citations import accept_citation

PUBLICATION = "interne_brouillon"
STILL_MISSING = ("document interne, seulement s'il existe déjà",)


def succeed_note(
    previous: dict,
    citations: list,
    *,
    predecessor_markdown_sha256: str,
    reference_period_statement: Optional[dict] = None,
) -> dict:
    if previous.get("publishable") is not False:
        raise AssetError(OUT_OF_DOMAIN, "le prédécesseur est un brouillon non publiable")
    if previous.get("october_2026", {}).get("status") != "absent":
        raise AssetError(OUT_OF_DOMAIN, "octobre 2026 reste exclu")
    if previous.get("review", {}).get("fiches_validated"):
        raise AssetError(OUT_OF_DOMAIN, "aucune fiche n'est validée")
    if len(predecessor_markdown_sha256) != 64:
        raise AssetError(INPUT_INVALID, "empreinte du prédécesseur obligatoire")
    if not citations:
        raise AssetError(INPUT_INVALID, "citation obligatoire")
    accepted = []
    for item in citations:
        record = accept_citation(item)
        accepted.append(record)
    statement = None
    if reference_period_statement is not None:
        if reference_period_statement.get("series_unchanged") is not True:
            raise AssetError(OUT_OF_DOMAIN, "la série déposée n'est pas réécrite")
        if reference_period_statement.get("deposited_index_unit") != "I15":
            raise AssetError(OUT_OF_DOMAIN, "l'indice déposé reste I15")
        text = str(reference_period_statement.get("statement") or "").strip()
        if not text:
            raise AssetError(INPUT_INVALID, "phrase de base obligatoire")
        statement = {
            "statement": text,
            "series_unchanged": True,
            "deposited_index_unit": "I15",
        }
    return {
        "publication": PUBLICATION,
        "publishable": False,
        "version": 2,
        "predecessor": "notes/note_hicp_2026-11-25.md",
        "predecessor_markdown_sha256": predecessor_markdown_sha256,
        "months_unchanged": True,
        "causality": "aucune",
        "recommendation": None,
        "october_2026": {
            "status": "absent",
            "reason": previous["october_2026"]["reason"],
        },
        "reference_period_statement": statement,
        "citations": accepted,
        "missing_documents": list(STILL_MISSING),
        "review": {
            "fiches_validated": [],
            "fiches_status": "candidate",
            "human_decisions_on": None,
        },
    }


def render_successor(note: dict) -> str:
    if note.get("publication") != PUBLICATION or note.get("publishable") is not False:
        raise AssetError(OUT_OF_DOMAIN, "brouillon non publiable exigé")
    if note.get("recommendation") is not None or note.get("review", {}).get("fiches_validated"):
        raise AssetError(OUT_OF_DOMAIN, "aucune fiche validée, aucune recommandation")
    if note.get("october_2026", {}).get("status") != "absent":
        raise AssetError(OUT_OF_DOMAIN, "octobre 2026 reste exclu")
    lines = [
        "# Note IPCH zone euro — brouillon interne v2 (non publiable)",
        "",
        "Cette version ne remplace pas le tableau archivé. "
        "Elle enregistre les citations déposées après la revue.",
        "",
        "Prédécesseur : " + note["predecessor"],
        "Empreinte markdown : " + note["predecessor_markdown_sha256"],
        "",
        "Octobre 2026 : " + note["october_2026"]["reason"] + ".",
        "Série inchangée : indice I15, base 2015=100.",
        "",
    ]
    statement = note.get("reference_period_statement")
    if statement:
        lines.append(
            "Les communiqués de janvier et février 2026 écrivent : « "
            + statement["statement"]
            + " ». La série déposée n'est pas réécrite."
        )
        lines.append("")
    lines.extend(["## Citations déposées, hors série", ""])
    for item in note["citations"]:
        lines.append(f"- {item['role']} — {item['path']}")
    lines.extend(["", "## Encore absent", ""])
    for item in note["missing_documents"]:
        lines.append(f"- {item}")
    lines.extend(
        [
            "",
            "Statut : brouillon interne, non publiable. "
            "Aucune fiche validée. Fiches encore candidates. "
            "Cette version n'a pas été relue.",
            "",
        ]
    )
    return "\n".join(lines)
