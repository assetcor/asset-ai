"""Lecture seule du statut E-15 (fiche datée + revue corpus). Aucune décision posée."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Optional

from asset_ia.contracts import validate
from asset_ia.errors import AssetError
from asset_ia.product.dated_parametre import DATED_KEY, DECISION_PATH, load_dated_parametre_decision
from asset_ia.product.pilot_preflight import (
    check_deposited_pilot_invariants,
    preflight_public,
    strict_preflight_issues,
)

_MISSING_WHEN_NULL = ("expires_on", "source", "recorded_at")


def human_blockers_remaining(*, dated_fiche: dict, review: dict) -> bool:
    if not dated_fiche["import_ready"]:
        return True
    if review["in_review_count"] > 0:
        return True
    if review["stale_item_ids"]:
        return True
    return False


def dated_fiche_status(*, decision_path: Optional[Path] = None) -> dict:
    path = decision_path or DECISION_PATH
    raw = json.loads(path.read_text(encoding="utf-8"))
    validate("dated_parametre_ipch.v1.json", raw)
    try:
        decision = load_dated_parametre_decision(path=path)
    except AssetError:
        decision = None
    import_ready = decision is not None
    missing: list[str] = []
    if not import_ready:
        if raw.get("expires_on") is None:
            missing = list(_MISSING_WHEN_NULL)
        else:
            if not raw.get("source"):
                missing.append("source")
            if not raw.get("recorded_at"):
                missing.append("recorded_at")
    return {
        "canonical_key": DATED_KEY,
        "import_ready": import_ready,
        "missing_fields": missing,
    }


def e15_status_from_public(public: dict) -> dict:
    pristine = False
    try:
        check_deposited_pilot_invariants(public)
        pristine = True
    except AssetError:
        pristine = False
    strict_ok = strict_preflight_issues(public) is None
    hints = public["review_journal_hints"]
    dated_fiche = dated_fiche_status()
    review = {
        "in_review_count": len(public["in_review"]),
        "journal_line_count": public["review_journal"]["line_count"],
        "stale_item_ids": list(hints["stale_item_ids"]),
        "historical_item_ids": list(hints["historical_item_ids"]),
        "under_review_item_ids": list(public["in_review"]),
    }
    payload = {
        "dated_fiche": dated_fiche,
        "review": review,
        "pristine_deposited": pristine,
        "screen_digests_aligned": public["screen_digests_aligned"],
        "publishable": public["publishable"],
        "strict_preflight_ok": strict_ok,
        "human_blockers_remaining": human_blockers_remaining(
            dated_fiche=dated_fiche,
            review=review,
        ),
    }
    validate("pilot_e15_status.v1.json", payload)
    return payload


def e15_status(corpus_root: Path) -> dict:
    return e15_status_from_public(preflight_public(corpus_root))


DATED_FICHE_PARCOURS_SKIP_REASON = (
    "expires_on non renseigné dans docs/produit/dated_parametre_ipch.json"
)


def dated_fiche_parcours_ready() -> bool:
    """Garde commune parcours K et e2e post-datée (`dated_fiche_status.import_ready`)."""
    return dated_fiche_status()["import_ready"]