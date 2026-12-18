"""Alignement tête de file E-15 / vague 1."""

from asset_ia.product.pilot_operator_dashboard import review_queue_head_alignment

KEY = "ck.inflation.biens_hors_energie_label"


def test_review_queue_head_aligned():
    block = review_queue_head_alignment(
        e15_next={"action": {"kind": "review_decision", "item_id": KEY}},
        vague1_next={"action": {"canonical_key": KEY, "order": 1}},
    )
    assert block["aligned"] is True
    assert block["e15_canonical_key"] == KEY


def test_review_queue_head_not_aligned():
    block = review_queue_head_alignment(
        e15_next={"action": {"kind": "dated_fiche"}},
        vague1_next={"action": {"canonical_key": KEY}},
    )
    assert block["aligned"] is False