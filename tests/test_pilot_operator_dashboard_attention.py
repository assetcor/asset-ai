"""Tags dashboard_attention."""

from asset_ia.product.pilot_operator_dashboard import dashboard_attention


def test_dashboard_adds_e15_playbook_tag():
    tags = dashboard_attention(
        e15_phase="review_decision",
        e15_blockers=True,
        vague1_tags=["dated_expiry:alert"],
    )
    assert tags == ["dated_expiry:alert", "e15_playbook:review_decision"]


def test_dashboard_clear_e15():
    tags = dashboard_attention(
        e15_phase="clear",
        e15_blockers=False,
        vague1_tags=[],
    )
    assert tags == []


def test_dashboard_propagates_kc_worksheet_tags():
    tags = dashboard_attention(
        e15_phase="clear",
        e15_blockers=False,
        vague1_tags=[
            "sd_adr_0024:accepted_for_pilot",
            "kc_publication:worksheets_s52_complete",
        ],
    )
    assert tags == [
        "sd_adr_0024:accepted_for_pilot",
        "kc_publication:worksheets_s52_complete",
    ]