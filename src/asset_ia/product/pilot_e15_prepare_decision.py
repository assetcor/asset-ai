"""Prépare un message knowledge.review.decision pour la prochaine action revue."""

from __future__ import annotations

from pathlib import Path

from asset_ia.contracts import validate
from asset_ia.errors import INPUT_INVALID, PRECONDITION_FAILED, AssetError
from asset_ia.messages import accept
from asset_ia.product.hicp_pilot import pilot_review_decision_from_corpus
from asset_ia.product.pilot_e15_next_action import next_human_action
from asset_ia.product.pilot_review_journal import verify_message_against_pilot_index


def prepare_decision_on_pilot_status(
    pilot_status: dict,
    item_id: str,
    *,
    decision: str,
    task_id: str,
    checklist: dict,
    verify_journal: bool = False,
) -> dict:
    from asset_ia.product.hicp_pilot import pilot_review_decision_message
    from asset_ia.product.pilot_review_journal import verify_message_against_pilot_status

    knowledge = pilot_status["knowledge"]
    if item_id not in pilot_status["in_review"]:
        raise AssetError(PRECONDITION_FAILED, "fiche hors revue active")
    message = pilot_review_decision_message(
        knowledge,
        task_id=task_id,
        canonical_key=item_id,
        decision=decision,
        checklist=checklist,
    )
    accept(message)
    payload = {
        "next_action": {"kind": "review_decision", "item_id": item_id},
        "decision_message": message,
    }
    if verify_journal:
        verify_message_against_pilot_status(pilot_status, message)
        payload = {**payload, "journal_dry_run_ok": True}
    validate("pilot_e15_prepared_decision.v1.json", payload)
    return payload


def prepare_decision_for_next_action(
    corpus_root: Path,
    next_block: dict,
    *,
    decision: str,
    task_id: str,
    checklist: dict,
    verify_journal: bool = False,
    pilot_status: dict | None = None,
) -> dict:
    action = next_block.get("action")
    if action is None:
        raise AssetError(PRECONDITION_FAILED, "aucune action humaine restante")
    if action["kind"] == "dated_fiche":
        raise AssetError(
            PRECONDITION_FAILED,
            "fiche datée produit à renseigner avant décision de revue",
        )
    if action["kind"] == "journal_stale":
        raise AssetError(PRECONDITION_FAILED, "journal périmé : corriger avant décision")
    if action["kind"] != "review_decision":
        raise AssetError(PRECONDITION_FAILED, "action suivante non traitable en décision")
    if pilot_status is not None:
        return prepare_decision_on_pilot_status(
            pilot_status,
            action["item_id"],
            decision=decision,
            task_id=task_id,
            checklist=checklist,
            verify_journal=verify_journal,
        )
    message = pilot_review_decision_from_corpus(
        corpus_root,
        item_id=action["item_id"],
        decision=decision,
        task_id=task_id,
        checklist=checklist,
    )
    accept(message)
    payload = {"next_action": action, "decision_message": message}
    if verify_journal:
        verify_message_against_pilot_index(corpus_root, message)
        payload = {**payload, "journal_dry_run_ok": True}
    validate("pilot_e15_prepared_decision.v1.json", payload)
    return payload


def prepare_next_decision(
    corpus_root: Path,
    *,
    decision: str,
    task_id: str,
    checklist: dict,
    verify_journal: bool = False,
) -> dict:
    return prepare_decision_for_next_action(
        corpus_root,
        next_human_action(corpus_root),
        decision=decision,
        task_id=task_id,
        checklist=checklist,
        verify_journal=verify_journal,
    )


def prepare_decision_for_item(
    corpus_root: Path,
    item_id: str,
    *,
    decision: str,
    task_id: str,
    checklist: dict,
    verify_journal: bool = False,
) -> dict:
    from asset_ia.product.pilot_e15_status import e15_status

    status = e15_status(corpus_root)
    review = status["review"]
    if item_id not in review["under_review_item_ids"]:
        raise AssetError(PRECONDITION_FAILED, "fiche hors revue active")
    if item_id in review["stale_item_ids"]:
        raise AssetError(PRECONDITION_FAILED, "journal périmé : corriger avant décision")
    if not status["dated_fiche"]["import_ready"]:
        raise AssetError(
            PRECONDITION_FAILED,
            "fiche datée produit à renseigner avant décision de revue",
        )
    next_block = {
        "action": {"kind": "review_decision", "item_id": item_id},
        "remaining_count": len(review["under_review_item_ids"]),
        "human_blockers_remaining": status["human_blockers_remaining"],
    }
    return prepare_decision_for_next_action(
        corpus_root,
        next_block,
        decision=decision,
        task_id=task_id,
        checklist=checklist,
        verify_journal=verify_journal,
    )


def _bundle_task_id(numeric_prefix: str, index: int) -> str:
    base = numeric_prefix.removeprefix("task-").strip()
    if not base.isdigit():
        raise AssetError(INPUT_INVALID, "préfixe task_id : chiffres seulement")
    suffix = f"{index:02d}"
    combined = base + suffix
    if not (4 <= len(combined) <= 12):
        raise AssetError(INPUT_INVALID, "task_id bundle hors longueur autorisée")
    from asset_ia.ids import require_id

    return require_id(f"task-{combined}")


def prepare_review_bundle(
    corpus_root: Path,
    *,
    decision: str,
    task_id_prefix: str,
    checklist: dict,
    verify_journal: bool = True,
) -> dict:
    from asset_ia.product.dated_parametre import load_dated_parametre_decision
    from asset_ia.product.hicp_pilot import build_pilot_candidates, pilot_governance

    if load_dated_parametre_decision() is None:
        raise AssetError(PRECONDITION_FAILED, "fiche datée produit à renseigner avant décision de revue")
    pilot_status = build_pilot_candidates(pilot_governance(), corpus_root=corpus_root)
    pending = list(pilot_status["in_review"])
    if not pending:
        raise AssetError(PRECONDITION_FAILED, "aucune revue en attente")
    items = []
    for index, item_id in enumerate(pending, start=1):
        task_id = _bundle_task_id(task_id_prefix, index)
        prepared = prepare_decision_on_pilot_status(
            pilot_status,
            item_id,
            decision=decision,
            task_id=task_id,
            checklist=checklist,
            verify_journal=verify_journal,
        )
        items.append({"item_id": item_id, "task_id": task_id, "prepared": prepared})
    payload = {
        "corpus_root": str(corpus_root.resolve()),
        "decision": decision,
        "item_count": len(items),
        "items": items,
    }
    validate("pilot_e15_review_bundle.v1.json", payload)
    return payload