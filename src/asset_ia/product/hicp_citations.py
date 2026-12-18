"""Citations déposées après l'archive. Elles n'entrent pas dans la série."""

from __future__ import annotations

from asset_ia.errors import INPUT_INVALID, OUT_OF_DOMAIN, AssetError

ROLES = frozenset(
    {
        "bulletin",
        "projections",
        "glossaire",
        "note_publication",
        "decomposition_differente",
    }
)


def accept_citation(record: dict) -> dict:
    for key in ("source", "retrieved_on", "content_hash", "role", "path"):
        if not str(record.get(key) or "").strip():
            raise AssetError(INPUT_INVALID, f"{key} obligatoire")
    if record["role"] not in ROLES:
        raise AssetError(INPUT_INVALID, "rôle de citation inconnu")
    if record.get("include_in_series") is not False:
        raise AssetError(OUT_OF_DOMAIN, "une citation n'entre pas dans la série")
    if record.get("october_2026") != "exclu":
        raise AssetError(OUT_OF_DOMAIN, "octobre 2026 reste exclu")
    return {
        "source": record["source"].strip(),
        "retrieved_on": record["retrieved_on"].strip(),
        "content_hash": record["content_hash"].strip(),
        "role": record["role"],
        "path": record["path"].strip(),
        "include_in_series": False,
        "october_2026": "exclu",
        "archive_unchanged": True,
    }
