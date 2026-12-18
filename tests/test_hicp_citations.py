"""Une citation déposée ne rallonge pas la série et ne rouvre pas octobre."""

import pytest

from asset_ia.errors import OUT_OF_DOMAIN, AssetError
from asset_ia.product.hicp_citations import accept_citation


def _record(**extra):
    payload = {
        "source": "eurostat",
        "retrieved_on": "2026-11-25",
        "content_hash": "a" * 64,
        "role": "note_publication",
        "path": "documents/eurostat/euro_indicators_2026-11-18.html",
        "include_in_series": False,
        "october_2026": "exclu",
    }
    payload.update(extra)
    return payload


def test_a_citation_stays_outside_the_series():
    accepted = accept_citation(_record())
    assert accepted["include_in_series"] is False
    assert accepted["october_2026"] == "exclu"
    assert accepted["archive_unchanged"] is True


def test_putting_a_citation_into_the_series_is_refused():
    with pytest.raises(AssetError) as caught:
        accept_citation(_record(include_in_series=True))
    assert caught.value.code == OUT_OF_DOMAIN
