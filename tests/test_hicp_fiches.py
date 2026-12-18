"""Les fiches IPCH sont proposées. Aucune n'est validée."""

import pytest

from asset_ia.errors import PRECONDITION_FAILED, AssetError
from asset_ia.product.hicp_fiches import propose_fiches


def _evidence() -> dict:
    digest = "a" * 64
    return {
        "manuel": {"path": "documents/eurostat/KS-GQ-24-003-EN-N.pdf", "content_hash": digest},
        "glossaire": {"path": "documents/ecb/glossary_hicp_2026-11-25.html", "content_hash": digest},
        "differentiel": {"path": "sd/controle_differentiel_2026-11-25.json", "content_hash": digest},
        "taux": {"path": "sd/prc_hicp_minr__eurostat__2026-11-25.csv", "content_hash": digest},
        "contributions": {"path": "sd/prc_hicp_ctr__eurostat__2026-11-25.csv", "content_hash": digest},
    }


def test_proposals_stay_candidate_and_the_dated_fiche_is_not_stored():
    proposal = propose_fiches(_evidence())
    assert proposal["fiches_validated"] == []
    assert [item["status"] for item in proposal["fiches"]] == ["candidate"] * 3
    dated = proposal["fiches"][2]
    assert dated["canonical_key"] == "ck.inflation.ea_energy_aat_neig_services_2025_2026"
    assert dated["storable"] is False
    assert dated["expires_on"] is None
    assert "2.5" not in dated["statement"]


def test_a_validated_status_is_refused():
    with pytest.raises(AssetError) as caught:
        propose_fiches(_evidence(), status="validated")
    assert caught.value.code == PRECONDITION_FAILED
