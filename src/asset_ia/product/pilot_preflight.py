"""État revue pilote avant décision humaine."""

from __future__ import annotations

from pathlib import Path

from asset_ia.product.hicp_pilot import (
    SCREEN_DIGESTS,
    active_screen_digests_aligned,
    build_pilot_candidates,
    pilot_governance,
)
from asset_ia.contracts import validate
from asset_ia.errors import PRECONDITION_FAILED, AssetError
from asset_ia.product.pilot_review_journal import (
    journal_review_hints,
    journal_summary,
    read_journal_entries,
    journal_path,
)


def revue_shared_from_build(status: dict, corpus_root: Path) -> dict:
    entries = read_journal_entries(journal_path(corpus_root))
    shared = {
        "publishable": status["publishable"],
        "in_review": status["in_review"],
        "review_packets": status["review_packets"],
        "review_journal": journal_summary(corpus_root),
        "review_journal_hints": journal_review_hints(
            entries,
            in_review=status["in_review"],
            review_packets=status["review_packets"],
        ),
    }
    validate("pilot_revue_shared.v1.json", shared)
    return shared


def preflight_public_from_build(status: dict, shared: dict) -> dict:
    public = {
        **shared,
        "dated_blocked": status["blocked"],
        "screen_digests_aligned": active_screen_digests_aligned(status),
    }
    validate("pilot_preflight_public.v1.json", public)
    return public


def preflight(corpus_root: Path) -> dict:
    status = build_pilot_candidates(pilot_governance(), corpus_root=corpus_root)
    shared = revue_shared_from_build(status, corpus_root)
    return {
        **preflight_public_from_build(status, shared),
        "knowledge_metrics": status["knowledge_metrics"],
    }


REVUE_SHARED_KEYS = (
    "publishable",
    "in_review",
    "review_packets",
    "review_journal",
    "review_journal_hints",
)


def preflight_public(corpus_root: Path) -> dict:
    block = preflight(corpus_root)
    return {key: value for key, value in block.items() if key != "knowledge_metrics"}


def revue_shared_from_public(public: dict) -> dict:
    shared = {key: public[key] for key in REVUE_SHARED_KEYS}
    validate("pilot_revue_shared.v1.json", shared)
    return shared


def review_index_payload(public: dict) -> dict:
    payload = {
        "in_review": public["in_review"],
        "review_packets": public["review_packets"],
        "publishable": public["publishable"],
        "dated_blocked": public["dated_blocked"],
    }
    validate("pilot_review_index.v1.json", payload)
    return payload


def review_index(corpus_root: Path) -> dict:
    return review_index_payload(preflight_public(corpus_root))


def pilot_hicp_indicators_ok(block: dict) -> dict:
    from asset_ia.product.pilot_e15_derived import e15_surfaces_from_public

    validate("knowledge_snapshot.v1.json", block["knowledge_metrics"])
    public = {key: value for key, value in block.items() if key != "knowledge_metrics"}
    surfaces = e15_surfaces_from_public(public)
    e15 = surfaces["e15_status"]
    human = surfaces["human_actions"]
    progress = surfaces["e15_progress"]
    next_action = surfaces["next_action"]
    payload = {
        "status": "ok",
        "publishable": block["publishable"],
        "screen_digests_aligned": block["screen_digests_aligned"],
        "in_review_count": len(block["in_review"]),
        "revalidation_open": block["knowledge_metrics"]["revalidation_open"],
        "dated_fiche_blocked": bool(block["dated_blocked"]),
        "review_packets": block["review_packets"],
        "review_journal": block["review_journal"],
        "review_journal_hints": block["review_journal_hints"],
        "e15_status": e15,
        "human_actions": human,
        "e15_progress": progress,
        "next_action": next_action,
    }
    validate("pilot_hicp_indicators.v1.json", payload)
    return payload


def check_deposited_pilot_invariants(public: dict) -> None:
    """Corpus déposé attendu : journal vide, six fiches en revue, empreintes stables."""
    from asset_ia.product.dated_parametre import load_dated_parametre_decision
    from asset_ia.product.hicp_pilot import (
        DATED_KEY,
        PILOT_DEPOSITED_IN_REVIEW_COUNT,
        SCREEN_DIGESTS,
    )

    journal = public.get("review_journal") or {}
    if journal.get("line_count", 0) != 0:
        raise AssetError(PRECONDITION_FAILED, "invariant déposé : journal non vide")
    if public.get("screen_digests_aligned") is not True:
        raise AssetError(PRECONDITION_FAILED, "invariant déposé : empreintes non alignées")
    screens = len(SCREEN_DIGESTS)
    if len(public.get("review_packets") or []) != screens:
        raise AssetError(PRECONDITION_FAILED, "invariant déposé : nombre de paquets")
    if len(public.get("in_review") or []) != PILOT_DEPOSITED_IN_REVIEW_COUNT:
        raise AssetError(PRECONDITION_FAILED, "invariant déposé : file de revue")
    if DATED_KEY in public.get("in_review") or []:
        raise AssetError(PRECONDITION_FAILED, "invariant déposé : fiche datée en revue")
    blocked = [
        row
        for row in public.get("dated_blocked") or []
        if row.get("canonical_key") == DATED_KEY
    ]
    dated_decision = load_dated_parametre_decision()
    if dated_decision is None:
        if len(blocked) != 1:
            raise AssetError(PRECONDITION_FAILED, "invariant déposé : fiche datée bloquée")
    elif blocked:
        raise AssetError(PRECONDITION_FAILED, "invariant déposé : fiche datée encore bloquée")
    if public.get("publishable") is not False:
        raise AssetError(PRECONDITION_FAILED, "invariant déposé : pilote publiable")
    for row in public["review_packets"]:
        key = row["canonical_key"]
        expected = SCREEN_DIGESTS.get(key)
        if expected is not None and row["packet_hash"] != expected:
            raise AssetError(PRECONDITION_FAILED, f"invariant déposé : empreinte {key}")
        if row.get("aligned_with_screen") is not True:
            raise AssetError(PRECONDITION_FAILED, f"invariant déposé : paquet non aligné {key}")


def strict_preflight_issues(payload: dict) -> str | None:
    hints = payload.get("review_journal_hints") or {}
    if hints.get("stale_item_ids"):
        return "lignes journal périmées (stale_item_ids non vide)"
    if payload.get("screen_digests_aligned") is False:
        return "empreintes différentes de l'écran déposé"
    return None