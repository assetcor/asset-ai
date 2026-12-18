from pathlib import Path

from asset_ia.contracts import validate
from asset_ia.product.pilot_e15_blocker_summary import e15_blocker_summary
from asset_ia.product.pilot_e15_status import dated_fiche_parcours_ready


def test_blocker_summary_product_only():
    payload = e15_blocker_summary(None)
    validate("pilot_e15_blocker_summary.v1.json", payload)
    assert payload["corpus"] is None
    dated_ready = dated_fiche_parcours_ready()
    assert payload["dated_fiche"]["import_ready"] is dated_ready
    assert payload["parcours_guard"]["parcours_ready"] is dated_ready