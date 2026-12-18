"""La revue du brouillon IPCH n'ouvre pas validated."""

import json

import pytest

from asset_ia.errors import PRECONDITION_FAILED, AssetError
from asset_ia.product.hicp_review import (
    archive_note,
    assert_archive,
    consign_review,
    consign_successor_review,
    prepare_successor_dossier,
    render_successor_dossier,
)

DECISIONS = {
    "months_and_scope": "oui",
    "gaps_without_correction": "oui",
    "aggregate_labels": "oui",
    "internal_draft_not_publishable": "oui",
    "fiches_validated": [],
}


def test_review_keeps_every_fiche_candidate():
    review = consign_review(DECISIONS)
    assert review["fiches_validated"] == []
    assert review["publishable"] is False
    assert review["checklist"]["provenance"] is False
    assert all(review["checklist"].values()) is False


def test_a_validated_fiche_is_refused():
    refused = dict(DECISIONS)
    refused["fiches_validated"] = ["ck.inflation.hicp_euro_area"]
    with pytest.raises(AssetError) as caught:
        consign_review(refused)
    assert caught.value.code == PRECONDITION_FAILED


def test_successor_dossier_leaves_the_decisions_open():
    note = {
        "version": 2,
        "publishable": False,
        "predecessor": "notes/note_hicp_2026-11-25.md",
        "predecessor_markdown_sha256": "a" * 64,
        "october_2026": {"status": "absent"},
        "citations": [{"path": "documents/ecb/glossary_hicp_2026-11-25.html"}],
        "review": {"fiches_validated": [], "human_decisions_on": None},
    }
    dossier = prepare_successor_dossier(note)
    assert dossier["reviewed"] is False
    assert dossier["fiches_validated"] == []
    assert all(value is None for value in dossier["decisions"].values())
    assert all(value is False for value in dossier["checklist"].values())
    text = render_successor_dossier(dossier)
    assert "non relu" in text
    assert "citations_hors_serie" in text


def test_successor_review_does_not_validate_a_fiche():
    review = consign_successor_review({key: "oui" for key in (
        "citations_hors_serie",
        "base_2025_signalee_serie_i15",
        "document_interne_absent",
        "v2_ne_remplace_pas_le_tableau",
    )})
    assert review["fiches_validated"] == []
    assert review["checklist"]["provenance"] is False
    assert review["decisions"]["base_2025_signalee_serie_i15"] == "oui"


def test_archive_pins_the_bytes_and_rejects_a_change():
    review = consign_review(DECISIONS)
    markdown = b"# brouillon\n"
    payload = json.dumps({"publication": "interne_brouillon"}).encode("utf-8")
    archive = archive_note(markdown=markdown, payload=payload, review=review)
    assert_archive(archive, markdown=markdown, payload=payload)
    with pytest.raises(AssetError) as caught:
        assert_archive(archive, markdown=b"# autre\n", payload=payload)
    assert caught.value.code == PRECONDITION_FAILED
