"""Surveillance Core Knowledge. Empreintes du paquet de revue, jamais inventées."""

from __future__ import annotations

from datetime import date
from typing import Optional

from asset_ia.akb.knowledge.review import packet_digest, review_packet
from asset_ia.akb.knowledge.store import CoreKnowledge


def expiry_packet_hashes(knowledge: CoreKnowledge, *, as_of: Optional[date] = None) -> dict:
    day = as_of or knowledge.governance.clock.now().date()
    hashes = {}
    for item in knowledge.items.values():
        if item["status"] not in {"validated", "contested"}:
            continue
        version = knowledge.versions[item["current_version_id"]]
        expires = version.get("expires_on")
        if not expires:
            continue
        if date.fromisoformat(expires) > day:
            continue
        item_id = item["item_id"]
        hashes[item_id] = packet_digest(review_packet(knowledge, item_id, actor="validation"))
    return hashes


def scan_expiries_with_current_packets(
    knowledge: CoreKnowledge,
    *,
    as_of: Optional[date] = None,
) -> list:
    hashes = expiry_packet_hashes(knowledge, as_of=as_of)
    if not hashes:
        return []
    return knowledge.scan_expiries(
        actor="surveillance",
        as_of=as_of,
        packet_hashes=hashes,
    )