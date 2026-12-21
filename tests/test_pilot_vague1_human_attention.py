"""Tags human_attention snapshot vague 1."""

from asset_ia.product.pilot_vague1_operator_snapshot import human_attention_tags


def test_human_attention_all_pending():
    tags = human_attention_tags(
        dated_expiry={"severity": "alert"},
        sd_decision={"status": "decision_pending"},
        e15_outillage={"review_decisions_pending": 6},
    )
    assert tags == [
        "dated_expiry:alert",
        "sd_adr_0024:decision_pending",
        "e15_journal:pending",
    ]


def test_human_attention_sd_accepted_on_corpus():
    tags = human_attention_tags(
        dated_expiry={"severity": "ok"},
        sd_decision={
            "status": "decision_pending",
            "corpus_worksheet": {
                "path": "notes/adr_0024_worksheet.json",
                "decision": "accept_for_pilot",
                "recorded_at": "2026-12-15T18:11:00+00:00",
            },
        },
        e15_outillage={"review_decisions_pending": 0},
    )
    assert tags == ["sd_adr_0024:accepted_for_pilot"]


def test_human_attention_clear():
    assert (
        human_attention_tags(
            dated_expiry={"severity": "ok"},
            sd_decision={"status": "clear"},
            e15_outillage={"review_decisions_pending": 0},
        )
        == []
    )


def test_human_attention_corpus_worksheets_complete():
    tags = human_attention_tags(
        dated_expiry={"severity": "ok"},
        sd_decision={"status": "clear"},
        e15_outillage={"review_decisions_pending": 0},
        corpus_checklists={"all_present": True, "all_all_true": True},
    )
    assert tags == ["kc_publication:worksheets_s52_complete"]


def test_human_attention_corpus_worksheets_missing():
    tags = human_attention_tags(
        dated_expiry={"severity": "ok"},
        sd_decision={"status": "clear"},
        e15_outillage={"review_decisions_pending": 0},
        corpus_checklists={"all_present": False, "all_all_true": False},
    )
    assert tags == ["kc_publication:worksheets_missing"]