from asset_ia.contracts import validate
from asset_ia.product.pilot_e15_dated_parcours_guard import dated_parcours_guard_payload
from asset_ia.product.pilot_e15_status import (
    DATED_FICHE_PARCOURS_SKIP_REASON,
    dated_fiche_parcours_ready,
)


def test_dated_parcours_guard_aligns_with_status():
    payload = dated_parcours_guard_payload()
    validate("pilot_e15_dated_parcours_guard.v1.json", payload)
    ready = dated_fiche_parcours_ready()
    assert payload["parcours_ready"] is ready
    if ready:
        assert payload["skip_reason"] is None
    else:
        assert payload["skip_reason"] == DATED_FICHE_PARCOURS_SKIP_REASON