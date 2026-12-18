"""Version suivante de la note : les citations n'entrent pas dans la série."""

import pytest

from asset_ia.errors import OUT_OF_DOMAIN, AssetError
from asset_ia.product.hicp_note_successor import render_successor, succeed_note


def _previous() -> dict:
    return {
        "publishable": False,
        "october_2026": {"status": "absent", "reason": "estimation rapide provisoire ; exclu volontairement"},
        "review": {"fiches_validated": [], "fiches_status": "candidate"},
        "months": [{"period": "2025-01", "annual_rate_pct": {"ensemble": "2.5"}}],
    }


def _citation() -> dict:
    return {
        "source": "eurostat",
        "retrieved_on": "2026-11-25",
        "content_hash": "abc",
        "role": "note_publication",
        "path": "documents/eurostat/releases/2-24022025-ap.html",
        "include_in_series": False,
        "october_2026": "exclu",
        "note": "4.0 en octobre 2026",
    }


def test_successor_keeps_the_series_and_drops_citation_figures():
    note = succeed_note(
        _previous(),
        [_citation()],
        predecessor_markdown_sha256="a" * 64,
        reference_period_statement={
            "statement": "The index reference period is also updated to 2025=100.",
            "series_unchanged": True,
            "deposited_index_unit": "I15",
        },
    )
    assert note["publishable"] is False
    assert note["review"]["fiches_validated"] == []
    assert note["october_2026"]["status"] == "absent"
    assert "months" not in note
    assert note["citations"][0]["path"].endswith("2-24022025-ap.html")
    assert "note" not in note["citations"][0]
    assert note["missing_documents"] == ["document interne, seulement s'il existe déjà"]
    text = render_successor(note)
    assert "non publiable" in text
    assert "n'a pas été relue" in text
    assert "4.0" not in text
    assert "2025=100" in text
    assert "I15" in text


def test_a_citation_cannot_enter_the_series():
    citation = _citation()
    citation["include_in_series"] = True
    with pytest.raises(AssetError) as caught:
        succeed_note(_previous(), [citation], predecessor_markdown_sha256="a" * 64)
    assert caught.value.code == OUT_OF_DOMAIN
