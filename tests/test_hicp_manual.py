from datetime import date, datetime, timezone

import pytest

from asset_ia.akb.library.catalog import register_institutional_sources
from asset_ia.akb.library.store import ResearchLibrary
from asset_ia.clock import Clock
from asset_ia.errors import INSUFFICIENT_DATA, AssetError
from asset_ia.governance import Governance
from asset_ia.akb.knowledge.store import CoreKnowledge
from asset_ia.product.hicp_manual import (
    ANNUAL_CONTRIBUTION_EXCERPT,
    add_annual_contribution_passage,
    ingest_manual,
    release_date,
)
from tests.test_library_pdf import render_pdf

_PAGE = """
<html dir="ltr" lang="en-GB">
<meta property="og:title" content="Harmonised Index of Consumer Prices (HICP) Methodological manual – 2024 edition">
<meta property="og:book:release_date" content="2024-02-28T10:00:00Z">
<meta property="og:book:author" content="Eurostat">
<span>doi:</span>
10.2785/055028
"""


def test_release_date_is_read_from_the_product_page():
    html = (
        '<meta property="og:book:release_date" content="2024-02-28T10:00:00Z">'
        " Manuscript completed in January 2024 and corrected in September 2024."
    )
    assert release_date(html) == date(2024, 2, 28)


def test_the_manual_keeps_the_date_title_language_and_doi_from_the_page(tmp_path):
    governance = Governance(Clock(datetime(2026, 11, 25, 9, 0, tzinfo=timezone.utc)))
    register_institutional_sources(governance)
    library = ResearchLibrary(governance, files_root=tmp_path)
    stored = ingest_manual(library, render_pdf("HICP"), _PAGE)
    assert stored["published_on"] == "2024-02-28"
    assert stored["title"].startswith("Harmonised Index of Consumer Prices")
    assert stored["language"] == "en-GB"
    assert stored["external_ids"]["doi"] == "10.2785/055028"
    assert stored["text_stored"] is True
    assert stored["verification_status"] == "importe_non_verifie"
    assert stored["authors"] == ["Eurostat"]


def test_section_8_6_3_becomes_a_passage_and_the_fiche_stays_candidate(tmp_path):
    governance = Governance(Clock(datetime(2026, 11, 25, 9, 0, tzinfo=timezone.utc)))
    register_institutional_sources(governance)
    library = ResearchLibrary(governance, files_root=tmp_path)
    text = ANNUAL_CONTRIBUTION_EXCERPT + " Section 8.6.3, page 279"
    stored = ingest_manual(library, render_pdf(text), _PAGE)
    passage = add_annual_contribution_passage(library, stored["current_version_id"])
    assert passage["section_path"] == "8.6.3"
    assert passage["page_from"] == 279
    assert passage["is_excerpt"] is True
    knowledge = CoreKnowledge(governance, library=library)
    knowledge.create_item(
        actor="investigation",
        canonical_key="ck.inflation.contribution_to_hicp",
        item_type="methode",
        nature="connaissance_reutilisable",
        title_fr="Contribution",
        title_en="Contribution",
        statement="La contribution publiée est recalculée par l'AQE.",
        limits="Pas de soustraction improvisée.",
        status="candidate",
    )
    evidence = knowledge.attach_evidence(
        "ck.inflation.contribution_to_hicp",
        actor="investigation",
        evidence_kind="passage",
        target_id=passage["passage_id"],
        role="calcul",
    )
    assert evidence["target_version"] == stored["current_version_id"]
    assert evidence["authors"] == ["Eurostat"]
    assert evidence["source_id"] == "eurostat"
    assert knowledge.items["ck.inflation.contribution_to_hicp"]["status"] == "candidate"


def test_a_month_without_a_day_is_not_a_release_date():
    with pytest.raises(AssetError) as error:
        release_date("corrected in September 2024")
    assert error.value.code == INSUFFICIENT_DATA
