"""Recherche fédérée. Module 4, §6.2. Droits avant classement. Pas de vecteur (V-LB-02)."""

from __future__ import annotations

from typing import Optional, Sequence

from asset_ia.errors import INPUT_INVALID, AssetError
from asset_ia.governance.access import can_read, require_actor
from asset_ia.governance.store import Governance

LIBRARY_STATUSES = [
    "importe_non_verifie",
    "metadonnees_verifiees",
    "contenu_verifie",
]


def federated_search(
    governance: Governance,
    *,
    actor: str,
    text: str,
    knowledge=None,
    library=None,
    modules: Optional[Sequence[str]] = None,
) -> dict:
    require_actor(actor)
    if not isinstance(text, str) or not text.strip():
        raise AssetError(INPUT_INVALID, "texte de requête obligatoire")
    wanted = list(modules) if modules is not None else ["knowledge", "library"]
    warnings = ["index vectoriel non branché (V-LB-02)"]
    queried = []
    ranked = []
    if "knowledge" in wanted and knowledge is not None and can_read(actor, "knowledge"):
        from asset_ia.akb.knowledge.retrieve import search_items

        queried.append("knowledge")
        hits = search_items(knowledge, text=text, actor=actor)
        warnings.extend(hits["warnings"])
        for card in hits["results"]:
            row = {
                "object_id": card["canonical_key"],
                "score": 200,
                "module": "knowledge",
                "status": card["status"],
                "title": card["title_fr"],
                "warnings": list(card["warnings"]),
            }
            alerts = card.get("revalidation_alerts")
            if alerts:
                row["revalidation_alerts"] = alerts
            ranked.append(row)
    if ranked:
        visible = governance.search(actor=actor, ranked=ranked)
        return {
            "results": visible,
            "coverage": {"modules_queried": queried, "vector_index": "non_branche"},
            "warnings": _unique(warnings),
        }
    if "library" in wanted and library is not None and can_read(actor, "library"):
        from asset_ia.akb.library.search import search as search_library

        queried.append("library")
        hits = search_library(
            library,
            {
                "text": text,
                "filters": {"verification_status": list(LIBRARY_STATUSES)},
                "mode": "fts",
                "k": 20,
            },
        )
        warnings.extend(hits["warnings"])
        for item in hits["results"]:
            ranked.append(
                {
                    "object_id": item["document_id"],
                    "score": int(item["scores"]["fts_matched"]),
                    "module": "library",
                    "title": item["document"]["title"],
                    "warnings": [],
                }
            )
    visible = governance.search(actor=actor, ranked=ranked)
    return {
        "results": visible,
        "coverage": {"modules_queried": queried, "vector_index": "non_branche"},
        "warnings": _unique(warnings),
    }


def _unique(values: Sequence[str]) -> list:
    seen = []
    for item in values:
        if item not in seen:
            seen.append(item)
    return seen
