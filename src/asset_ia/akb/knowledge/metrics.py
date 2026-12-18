"""Indicateurs Core Knowledge. Les chiffres viennent du dépôt, pas d'un texte."""

from __future__ import annotations

from collections import Counter
from decimal import Decimal

from asset_ia.akb.knowledge.store import CoreKnowledge
from asset_ia.akb.knowledge.vocab import STATUSES
from asset_ia.contracts import validate
from asset_ia.errors import INSUFFICIENT_DATA, AssetError
from asset_ia.values import reject_floats


def snapshot(knowledge: CoreKnowledge) -> dict:
    counts = Counter(item["status"] for item in knowledge.items.values())
    total = sum(counts.values())
    if total < 1:
        raise AssetError(INSUFFICIENT_DATA, "aucune fiche à mesurer")
    contested = counts.get("contested", 0)
    backlog = counts.get("candidate", 0) + counts.get("under_review", 0)
    from asset_ia.akb.knowledge.vocab import REVALIDATION_QUEUE_OPEN

    open_queue = sum(
        1 for row in knowledge.queue.values() if row["status"] == REVALIDATION_QUEUE_OPEN
    )
    share = {
        "found": contested,
        "expected": total,
        "share": format(Decimal(contested) / Decimal(total), "f"),
    }
    reject_floats(share, "contested_share")
    payload = {
        "counts": {status: counts.get(status, 0) for status in sorted(STATUSES)},
        "review_backlog": backlog,
        "revalidation_open": open_queue,
        "revalidation_queue": knowledge.open_queue_rows(),
        "contested_share": share,
    }
    reject_floats(payload, "knowledge_snapshot")
    validate("knowledge_snapshot.v1.json", payload)
    return payload
