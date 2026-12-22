"""Journal des validations KC (`valider`) sur corpus pilote déposé (ADR-0025 option A)."""

from __future__ import annotations

import json
from pathlib import Path

from asset_ia.akb.knowledge.review import packet_digest, review_packet
from asset_ia.akb.knowledge.vocab import CHECKLIST_KEYS
from asset_ia.contracts import validate
from asset_ia.errors import PRECONDITION_FAILED, AssetError
from asset_ia.messages import accept
import asset_ia.product.hicp_pilot as hicp_pilot
from asset_ia.product.hicp_pilot import (
    build_pilot_candidates,
    pilot_governance,
    SCREEN_DIGESTS,
)

PILOT_KC_VALIDATION_JOURNAL = Path("notes") / "pilot_kc_validation_journal.jsonl"
KC_VALIDATION_DECISION = "valider"


def journal_path(corpus_root: Path) -> Path:
    return Path(corpus_root) / PILOT_KC_VALIDATION_JOURNAL


def read_journal_entries(journal: Path) -> list[dict]:
    if not journal.is_file():
        return []
    entries = []
    for line_no, raw in enumerate(journal.read_text(encoding="utf-8").splitlines(), start=1):
        line = raw.strip()
        if not line:
            continue
        try:
            entry = json.loads(line)
        except json.JSONDecodeError as error:
            raise AssetError(
                PRECONDITION_FAILED,
                f"journal KC illisible ligne {line_no}",
            ) from error
        validate("pilot_kc_validation_journal_entry.v1.json", entry)
        entries.append(entry)
    return entries


def entry_from_message(message: dict, *, recorded_at: str) -> dict:
    accept(message)
    if message.get("message_type") != "knowledge.review.decision":
        raise AssetError(PRECONDITION_FAILED, "message non décision de revue")
    if message.get("sender") != "validation":
        raise AssetError(PRECONDITION_FAILED, "seul validation peut journaliser")
    payload = message["payload"]
    if payload.get("decision") != KC_VALIDATION_DECISION:
        raise AssetError(PRECONDITION_FAILED, "seul valider est journalisé ici")
    checklist = payload["checklist"]
    if not all(checklist.get(key) is True for key in CHECKLIST_KEYS):
        raise AssetError(PRECONDITION_FAILED, "checklist incomplète pour valider")
    entry = {
        "item_id": payload["item_id"],
        "decision": KC_VALIDATION_DECISION,
        "checklist": payload["checklist"],
        "packet_hash": payload["packet_hash"],
        "task_id": message["task_id"],
        "recorded_at": recorded_at,
        "actor": "validation",
    }
    validate("pilot_kc_validation_journal_entry.v1.json", entry)
    return entry


def verify_kc_validation_message_against_pilot(corpus_root: Path, message: dict) -> None:
    accept(message)
    payload = message["payload"]
    item_id = payload["item_id"]
    status = build_pilot_candidates(pilot_governance(), corpus_root=corpus_root)
    knowledge = status["knowledge"]
    if item_id not in knowledge.items:
        raise AssetError(PRECONDITION_FAILED, "fiche absente du registre")
    item_status = knowledge.items[item_id]["status"]
    if item_status == "validated":
        raise AssetError(PRECONDITION_FAILED, "fiche déjà validée KC")
    if item_status not in {"candidate", "under_review"}:
        raise AssetError(PRECONDITION_FAILED, "fiche hors candidate pour validation KC")
    screen = SCREEN_DIGESTS.get(item_id)
    if screen is None or payload["packet_hash"] != screen:
        raise AssetError(PRECONDITION_FAILED, "empreinte différente de l'écran déposé")


def append_kc_validation_entry(
    corpus_root: Path,
    message: dict,
    *,
    recorded_at: str,
    verify_index: bool = True,
) -> Path:
    if verify_index:
        verify_kc_validation_message_against_pilot(corpus_root, message)
    entry = entry_from_message(message, recorded_at=recorded_at)
    path = journal_path(corpus_root)
    for prior in read_journal_entries(path):
        if (
            prior["item_id"] == entry["item_id"]
            and prior["packet_hash"] == entry["packet_hash"]
        ):
            raise AssetError(PRECONDITION_FAILED, "entrée journal KC déjà présente")
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(entry, ensure_ascii=False) + "\n")
    return path


def _packet_hash_after_open_review(
    knowledge,
    item_id: str,
    *,
    actor: str,
    cited: str,
) -> str:
    live = packet_digest(review_packet(knowledge, item_id, actor=actor))
    screen = hicp_pilot.SCREEN_DIGESTS.get(item_id)
    if screen is not None:
        if cited != screen:
            raise AssetError(
                PRECONDITION_FAILED,
                "empreinte journal différente de l'écran déposé",
            )
        if live != screen:
            raise AssetError(
                PRECONDITION_FAILED,
                "paquet courant différent de l'écran déposé",
            )
        return screen
    if cited != live:
        raise AssetError(PRECONDITION_FAILED, "paquet de revue périmé")
    return live


def replay_pilot_kc_validation_journal(
    knowledge,
    journal: Path,
    *,
    review_digests: dict | None = None,
) -> list[str]:
    if not journal.is_file():
        return []
    applied: list[str] = []
    for line_no, raw in enumerate(journal.read_text(encoding="utf-8").splitlines(), start=1):
        line = raw.strip()
        if not line:
            continue
        try:
            entry = json.loads(line)
        except json.JSONDecodeError as error:
            raise AssetError(
                PRECONDITION_FAILED,
                f"journal KC illisible ligne {line_no}",
            ) from error
        validate("pilot_kc_validation_journal_entry.v1.json", entry)
        item_id = entry["item_id"]
        status = knowledge.items[item_id]["status"]
        if status == "validated":
            continue
        if status == "candidate":
            knowledge.submit_review(
                item_id,
                actor="investigation",
                reviewer="validation",
            )
        elif status != "under_review":
            raise AssetError(
                PRECONDITION_FAILED,
                f"journal KC incompatible avec le statut de {item_id}",
            )
        _ = review_digests
        packet_hash = _packet_hash_after_open_review(
            knowledge,
            item_id,
            actor=entry["actor"],
            cited=entry["packet_hash"],
        )
        from asset_ia.product.hicp_pilot import pilot_kc_validation_apply

        pilot_kc_validation_apply(
            knowledge,
            item_id,
            checklist=entry["checklist"],
            packet_hash=packet_hash,
            actor=entry["actor"],
        )
        applied.append(item_id)
    return applied