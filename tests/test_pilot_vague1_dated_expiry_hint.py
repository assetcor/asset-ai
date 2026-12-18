"""Severity et checklist hint expires_on."""

from asset_ia.product.pilot_vague1_dated_expiry_hint import (
    _checklist_for_severity,
    expiry_severity,
)


def test_expiry_severity_states():
    assert expiry_severity({}) == "missing"
    assert expiry_severity({"expires_on": "2026-12-17"}) == "ok"
    assert expiry_severity({"expires_on": "2026-12-17", "expires_on_alert": True}) == "alert"
    assert expiry_severity({"expires_on": "2026-01-01", "expires_on_past_due": True}) == "past_due"


def test_checklist_non_empty():
    for sev in ("ok", "alert", "past_due", "missing"):
        assert _checklist_for_severity(sev)