"""Flags d alerte expires_on (vague 1, fiche datée)."""

from asset_ia.product.pilot_vague1_priorities import dated_expiry_flags


def test_dated_expiry_flags_none():
    assert dated_expiry_flags(None) == {}


def test_dated_expiry_flags_past_due():
    assert dated_expiry_flags(-1) == {"expires_on_past_due": True}


def test_dated_expiry_flags_alert_window():
    assert dated_expiry_flags(3) == {"expires_on_alert": True}
    assert dated_expiry_flags(0) == {"expires_on_alert": True}


def test_dated_expiry_flags_clear():
    assert dated_expiry_flags(4) == {}