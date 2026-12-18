from asset_ia.contracts import validate
from asset_ia.product.dated_parametre import DATED_KEY
from asset_ia.product.dated_parametre_pending import (
    PENDING_EXPIRES_ON,
    PENDING_SOURCE,
    pending_dated_parametre_payload,
    preview_pending_dated_parametre,
)


def test_pending_payload_validates():
    payload = pending_dated_parametre_payload(recorded_at="2026-12-10T14:00:00+00:00")
    validate("dated_parametre_ipch.v1.json", payload)
    assert payload["canonical_key"] == DATED_KEY
    assert payload["expires_on"] == PENDING_EXPIRES_ON
    assert payload["source"] == PENDING_SOURCE


def test_preview_has_null_recorded_at():
    preview = preview_pending_dated_parametre()
    assert preview["expires_on"] == PENDING_EXPIRES_ON
    assert preview["recorded_at"] is None