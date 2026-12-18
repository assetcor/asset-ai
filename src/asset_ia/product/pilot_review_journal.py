"""Journal des décisions de revue pilote IPCH sur le corpus déposé."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Optional

from asset_ia.akb.knowledge.review import packet_digest, review_packet
from asset_ia.contracts import validate
from asset_ia.errors import PRECONDITION_FAILED, AssetError
from asset_ia.messages import accept
import asset_ia.product.hicp_pilot as hicp_pilot

PILOT_REVIEW_JOURNAL = Path("notes") / "pilot_review_journal.jsonl"
ALLOWED_DECISIONS = frozenset({"complements", "rejeter", "valider"})
PILOT_APPEND_DECISIONS = frozenset({"complements", "rejeter"})
PILOT_HUMAN_DECISIONS = PILOT_APPEND_DECISIONS


def journal_path(corpus_root: Path) -> Path:
    return Path(corpus_root) / PILOT_REVIEW_JOURNAL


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
                f"journal illisible ligne {line_no}",
            ) from error
        validate("pilot_review_journal_entry.v1.json", entry)
        entries.append(entry)
    return entries


def journal_review_hints(
    entries: list[dict],
    *,
    in_review: list[str],
    review_packets: list[dict],
) -> dict:
    by_id = {row["canonical_key"]: row for row in review_packets}
    in_set = set(in_review)
    stale_item_ids: list[str] = []
    historical_item_ids: list[str] = []
    for entry in entries:
        item_id = entry["item_id"]
        if item_id not in in_set:
            historical_item_ids.append(item_id)
            continue
        row = by_id.get(item_id)
        if row is None or entry["packet_hash"] != row["packet_hash"]:
            stale_item_ids.append(item_id)
    return {
        "stale_item_ids": sorted(set(stale_item_ids)),
        "historical_item_ids": sorted(set(historical_item_ids)),
    }


def journal_summary(corpus_root: Path) -> dict:
    path = journal_path(corpus_root)
    entries = read_journal_entries(path)
    summary = {
        "path": str(path),
        "present": path.is_file(),
        "line_count": len(entries),
        "entries": [
            {
                "item_id": row["item_id"],
                "decision": row["decision"],
                "task_id": row["task_id"],
                "recorded_at": row["recorded_at"],
            }
            for row in entries
        ],
    }
    validate("pilot_review_journal_summary.v1.json", summary)
    return summary


def verify_message_against_pilot_status(pilot_status: dict, message: dict) -> dict:
    accept(message)
    payload = message["payload"]
    item_id = payload["item_id"]
    knowledge = pilot_status["knowledge"]
    if item_id not in knowledge.items:
        raise AssetError(PRECONDITION_FAILED, "fiche absente du registre")
    if knowledge.items[item_id]["status"] != "under_review":
        raise AssetError(PRECONDITION_FAILED, "fiche hors revue active")
    row = next(
        (packet for packet in pilot_status["review_packets"] if packet["canonical_key"] == item_id),
        None,
    )
    if row is None:
        raise AssetError(PRECONDITION_FAILED, "fiche absente de la file de revue")
    if payload["packet_hash"] != row["packet_hash"]:
        raise AssetError(PRECONDITION_FAILED, "empreinte différente de l'index courant")
    screen = hicp_pilot.SCREEN_DIGESTS.get(item_id)
    if screen is not None and payload["packet_hash"] != screen:
        raise AssetError(PRECONDITION_FAILED, "empreinte différente de l'écran déposé")
    return row


def verify_message_against_pilot_index(corpus_root: Path, message: dict) -> dict:
    from asset_ia.product.hicp_pilot import build_pilot_candidates, pilot_governance

    pilot_status = build_pilot_candidates(pilot_governance(), corpus_root=corpus_root)
    return verify_message_against_pilot_status(pilot_status, message)


def entry_from_message(message: dict, *, recorded_at: str) -> dict:
    accept(message)
    if message.get("message_type") != "knowledge.review.decision":
        raise AssetError(PRECONDITION_FAILED, "message non décision de revue")
    if message.get("sender") != "validation":
        raise AssetError(PRECONDITION_FAILED, "seul validation peut journaliser")
    payload = message["payload"]
    entry = {
        "item_id": payload["item_id"],
        "decision": payload["decision"],
        "checklist": payload["checklist"],
        "packet_hash": payload["packet_hash"],
        "task_id": message["task_id"],
        "recorded_at": recorded_at,
        "actor": "validation",
    }
    validate("pilot_review_journal_entry.v1.json", entry)
    return entry


def append_journal_entry(
    corpus_root: Path,
    message: dict,
    *,
    recorded_at: str,
    verify_index: bool = True,
) -> Path:
    if verify_index:
        verify_message_against_pilot_index(corpus_root, message)
    entry = entry_from_message(message, recorded_at=recorded_at)
    if entry["decision"] not in ALLOWED_DECISIONS:
        raise AssetError(PRECONDITION_FAILED, "décision hors workflow S5.2")
    if entry["decision"] not in PILOT_APPEND_DECISIONS:
        raise AssetError(
            PRECONDITION_FAILED,
            "validation pilote interdite via journal dans ce périmètre",
        )
    path = journal_path(corpus_root)
    for prior in read_journal_entries(path):
        if (
            prior["item_id"] == entry["item_id"]
            and prior["packet_hash"] == entry["packet_hash"]
        ):
            raise AssetError(PRECONDITION_FAILED, "entrée journal déjà présente")
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(entry, ensure_ascii=False) + "\n")
    return path


def replay_pilot_review_journal(
    knowledge,
    journal: Path,
    *,
    review_digests: Optional[dict] = None,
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
                f"journal illisible ligne {line_no}",
            ) from error
        validate("pilot_review_journal_entry.v1.json", entry)
        item_id = entry["item_id"]
        status = knowledge.items[item_id]["status"]
        if status == "under_review":
            live = packet_digest(
                review_packet(knowledge, item_id, actor=entry["actor"])
            )
            cited = entry["packet_hash"]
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
                packet_hash = cited
            else:
                if review_digests is not None:
                    frozen = review_digests.get(item_id)
                    if frozen is None:
                        raise AssetError(
                            PRECONDITION_FAILED,
                            "fiche absente des empreintes de revue courantes",
                        )
                    if live != frozen:
                        raise AssetError(PRECONDITION_FAILED, "paquet de revue périmé")
                    packet_hash = frozen
                elif live != cited:
                    raise AssetError(PRECONDITION_FAILED, "paquet de revue périmé")
                else:
                    packet_hash = cited
            knowledge.decide_review(
                item_id,
                actor=entry["actor"],
                decision=entry["decision"],
                checklist=entry["checklist"],
                packet_hash=packet_hash,
            )
            applied.append(item_id)
        elif status in {"rejected", "candidate", "validated"}:
            continue
        else:
            raise AssetError(
                PRECONDITION_FAILED,
                f"journal incompatible avec le statut de {item_id}",
            )
    return applied