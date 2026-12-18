from pathlib import Path

import pytest

from asset_ia.contracts import validate
from asset_ia.product.pilot_hicp_sd_reverify import reverify_deposited_sd


def _corpus() -> Path:
    return Path("/Users/gab/Documents/asset-ia-corpus")


@pytest.mark.skipif(not (_corpus() / "sd" / "controle_differentiel_2026-11-25.json").is_file(), reason="corpus SD déposé absent")
def test_reverify_deposited_sd_matches_pinned_controle():
    payload = reverify_deposited_sd(_corpus())
    validate("pilot_hicp_sd_reverify.v1.json", payload)
    assert payload["differential_matches_pinned_controle"] is True
    assert payload["communique_primary_present"] is True
    assert len(payload["transcription_gaps"]) == 2