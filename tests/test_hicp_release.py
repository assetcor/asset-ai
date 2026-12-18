from datetime import datetime, timezone

import pytest

from asset_ia.akb.knowledge.store import CoreKnowledge
from asset_ia.akb.library.catalog import register_institutional_sources
from asset_ia.akb.library.store import ResearchLibrary
from asset_ia.clock import Clock
from asset_ia.errors import INSUFFICIENT_DATA, AssetError
from asset_ia.governance import Governance
from asset_ia.product.hicp_import import import_candidates, knowledge_payloads, load_theme_rules
from asset_ia.product.hicp_release import (
    ADDITIVITY_SECTION,
    ADDITIVITY_SENTENCE,
    COMPOSITION_SECTION,
    COMPOSITION_SENTENCE,
    EA21_SENTENCE,
    EFFECTED_SECTION,
    EFFECTED_SENTENCE,
    EXCLUDING_ENERGY_LABEL,
    EXCLUDING_ENERGY_SECTION,
    FLASH_SCHEDULE_SECTION,
    FLASH_SCHEDULE_SENTENCE,
    SECTION,
    SENTENCE,
    register_additivity_note,
    register_classification_release,
    register_composition_note,
    register_effected_release,
    register_energy_revision_note,
    register_excluding_energy_label,
    register_october_flash_schedule,
)
from asset_ia.product.hicp_release import REVISION_SECTION, REVISION_SENTENCE

_PAGE = f"""
<html lang="en-GB">
<meta property="og:title" content="Annual inflation stable at 2.1% in the euro area">
<meta property="article:published_time" content="2025-12-17T10:00:00Z">
<link href="https://ec.europa.eu/eurostat/web/products-euro-indicators/w/2-17122025-ap" rel="canonical">
Euro indicators
{SECTION}
{SENTENCE}
"""


def test_the_classification_sentence_is_context_and_the_rule_stays_candidate():
    governance = Governance(Clock(datetime(2026, 11, 25, 9, 0, tzinfo=timezone.utc)))
    register_institutional_sources(governance)
    library = ResearchLibrary(governance)
    stored = register_classification_release(library, _PAGE)
    assert stored["document"]["published_on"] == "2025-12-17"
    assert stored["document"]["doc_type"] == "statistique"
    assert stored["document"]["text_stored"] is False
    assert stored["document"]["authors"] == []
    assert stored["passage"]["is_excerpt"] is True
    assert stored["passage"]["section_path"] == SECTION
    assert stored["series_unchanged"] is True
    knowledge = CoreKnowledge(governance, library=library)
    imported = import_candidates(knowledge, load_theme_rules())
    evidence = knowledge.attach_evidence(
        "ck.inflation.classification_break",
        actor="investigation",
        evidence_kind="passage",
        target_id=stored["passage"]["passage_id"],
        role="contexte",
    )
    assert evidence["role"] == "contexte"
    assert evidence["source_id"] == "eurostat"
    assert evidence["authors"] == []
    assert "ck.inflation.classification_break" in imported["created"]
    assert knowledge.items["ck.inflation.classification_break"]["status"] == "candidate"


def test_the_effected_base_sentence_is_context_and_the_series_stays():
    governance = Governance(Clock(datetime(2026, 11, 25, 9, 0, tzinfo=timezone.utc)))
    register_institutional_sources(governance)
    library = ResearchLibrary(governance)
    page = _PAGE.replace(SECTION, EFFECTED_SECTION).replace(SENTENCE, EFFECTED_SENTENCE)
    page = page.replace("2025-12-17T10:00:00Z", "2026-02-25T10:00:00Z")
    stored = register_effected_release(library, page)
    assert stored["document"]["published_on"] == "2026-02-25"
    assert stored["passage"]["section_path"] == EFFECTED_SECTION
    assert stored["document"]["text_stored"] is False
    assert stored["series_unchanged"] is True
    knowledge = CoreKnowledge(governance, library=library)
    import_candidates(knowledge, load_theme_rules())
    evidence = knowledge.attach_evidence(
        "ck.inflation.classification_break",
        actor="investigation",
        evidence_kind="passage",
        target_id=stored["passage"]["passage_id"],
        role="contexte",
    )
    assert evidence["role"] == "contexte"
    assert knowledge.items["ck.inflation.classification_break"]["status"] == "candidate"
    with pytest.raises(AssetError) as error:
        register_effected_release(library, page.replace(EFFECTED_SENTENCE, "no announcement"))
    assert error.value.code == INSUFFICIENT_DATA


def test_the_ea20_ea21_sentence_is_context_and_the_definition_stays_candidate():
    governance = Governance(Clock(datetime(2026, 11, 25, 9, 0, tzinfo=timezone.utc)))
    register_institutional_sources(governance)
    library = ResearchLibrary(governance)
    page = f"""
    <html lang="en-GB">
    <meta property="og:title" content="Annual inflation up to 4.0% in the euro area">
    <meta property="article:published_time" content="2026-11-18T10:00:00Z">
    <link href="https://ec.europa.eu/eurostat/web/products-euro-indicators/w/2-18112026-ap" rel="canonical">
    Euro indicators
    {COMPOSITION_SECTION}
    {EA21_SENTENCE} .
    {COMPOSITION_SENTENCE}
    4.0%
    """
    stored = register_composition_note(library, page)
    assert stored["passage"]["text"] == COMPOSITION_SENTENCE
    assert "%" not in stored["passage"]["text"]
    assert stored["document"]["text_stored"] is False
    assert stored["series_unchanged"] is True
    knowledge = CoreKnowledge(governance, library=library)
    import_candidates(knowledge, knowledge_payloads())
    evidence = knowledge.attach_evidence(
        "ck.inflation.hicp_euro_area",
        actor="investigation",
        evidence_kind="passage",
        target_id=stored["passage"]["passage_id"],
        role="contexte",
    )
    assert evidence["role"] == "contexte"
    assert evidence["source_id"] == "eurostat"
    assert knowledge.items["ck.inflation.hicp_euro_area"]["status"] == "candidate"
    with pytest.raises(AssetError) as error:
        register_composition_note(library, page.replace(EA21_SENTENCE, "no membership"))
    assert error.value.code == INSUFFICIENT_DATA


def test_the_energy_revision_sentence_excludes_rates_and_october():
    governance = Governance(Clock(datetime(2026, 11, 25, 9, 0, tzinfo=timezone.utc)))
    register_institutional_sources(governance)
    library = ResearchLibrary(governance)
    page = f"""
    <html lang="en-GB">
    <meta property="og:title" content="Annual inflation up to 4.0% in the euro area">
    <meta property="article:published_time" content="2026-11-18T10:00:00Z">
    <link href="https://ec.europa.eu/eurostat/web/products-euro-indicators/w/2-18112026-ap" rel="canonical">
    Euro indicators
    {REVISION_SECTION}
    {REVISION_SENTENCE}
    As a consequence, revised from 18.9% to 19.0%, and from 1.71 to 1.72. The October 2026 euro area.
    """
    stored = register_energy_revision_note(library, page)
    assert stored["passage"]["text"] == REVISION_SENTENCE
    assert "%" not in stored["passage"]["text"]
    assert "October 2026" not in stored["passage"]["text"]
    assert stored["october_2026"] == "exclu"
    knowledge = CoreKnowledge(governance, library=library)
    import_candidates(knowledge, knowledge_payloads())
    evidence = knowledge.attach_evidence(
        "ck.inflation.contribution_to_hicp",
        actor="investigation",
        evidence_kind="passage",
        target_id=stored["passage"]["passage_id"],
        role="contexte",
    )
    assert evidence["role"] == "contexte"
    assert knowledge.items["ck.inflation.contribution_to_hicp"]["status"] == "candidate"
    with pytest.raises(AssetError) as error:
        register_energy_revision_note(library, page.replace(REVISION_SENTENCE, "no revision"))
    assert error.value.code == INSUFFICIENT_DATA


def test_the_additivity_sentence_is_method_context_without_a_rate():
    governance = Governance(Clock(datetime(2026, 11, 25, 9, 0, tzinfo=timezone.utc)))
    register_institutional_sources(governance)
    library = ResearchLibrary(governance)
    page = f"""
    <html lang="en-GB">
    <meta property="og:title" content="Annual inflation up to 4.0% in the euro area">
    <meta property="article:published_time" content="2026-11-18T10:00:00Z">
    <link href="https://ec.europa.eu/eurostat/web/products-euro-indicators/w/2-18112026-ap" rel="canonical">
    Euro indicators
    {ADDITIVITY_SECTION}
    {ADDITIVITY_SENTENCE}
    4.0%
    """
    stored = register_additivity_note(library, page)
    assert stored["passage"]["text"] == ADDITIVITY_SENTENCE
    assert "%" not in stored["passage"]["text"]
    assert stored["document"]["text_stored"] is False
    knowledge = CoreKnowledge(governance, library=library)
    import_candidates(knowledge, knowledge_payloads())
    evidence = knowledge.attach_evidence(
        "ck.inflation.contribution_to_hicp",
        actor="investigation",
        evidence_kind="passage",
        target_id=stored["passage"]["passage_id"],
        role="contexte",
    )
    assert evidence["role"] == "contexte"
    assert knowledge.items["ck.inflation.contribution_to_hicp"]["status"] == "candidate"
    with pytest.raises(AssetError) as error:
        register_additivity_note(library, page.replace(ADDITIVITY_SENTENCE, "no additivity"))
    assert error.value.code == INSUFFICIENT_DATA


def test_the_october_flash_schedule_is_cutoff_context_without_a_rate():
    governance = Governance(Clock(datetime(2026, 11, 25, 9, 0, tzinfo=timezone.utc)))
    register_institutional_sources(governance)
    library = ResearchLibrary(governance)
    page = f"""
    <html lang="en-GB">
    <meta property="og:title" content="Annual inflation up to 3.8% in the euro area">
    <meta property="article:published_time" content="2026-10-16T10:00:00Z">
    <link href="https://ec.europa.eu/eurostat/web/products-euro-indicators/w/2-16102026-ap" rel="canonical">
    Euro indicators
    {FLASH_SCHEDULE_SECTION}
    {FLASH_SCHEDULE_SENTENCE}
    3.8%
    """
    stored = register_october_flash_schedule(library, page)
    assert stored["passage"]["text"] == FLASH_SCHEDULE_SENTENCE
    assert "%" not in stored["passage"]["text"]
    assert stored["october_2026"] == "exclu"
    assert stored["document"]["text_stored"] is False
    knowledge = CoreKnowledge(governance, library=library)
    imported = import_candidates(knowledge, load_theme_rules())
    evidence = knowledge.attach_evidence(
        "ck.inflation.cutoff_september_2026",
        actor="investigation",
        evidence_kind="passage",
        target_id=stored["passage"]["passage_id"],
        role="contexte",
    )
    assert evidence["role"] == "contexte"
    assert "ck.inflation.cutoff_september_2026" in imported["created"]
    assert knowledge.items["ck.inflation.cutoff_september_2026"]["status"] == "candidate"
    with pytest.raises(AssetError) as error:
        register_october_flash_schedule(library, page.replace(FLASH_SCHEDULE_SENTENCE, "no flash"))
    assert error.value.code == INSUFFICIENT_DATA


def test_the_eurostat_label_is_stored_without_the_table_rates():
    governance = Governance(Clock(datetime(2026, 11, 25, 9, 0, tzinfo=timezone.utc)))
    register_institutional_sources(governance)
    library = ResearchLibrary(governance)
    page = f"""
    <html lang="en-GB">
    <meta property="og:title" content="Annual inflation up to 4.0% in the euro area">
    <meta property="article:published_time" content="2026-11-18T10:00:00Z">
    <link href="https://ec.europa.eu/eurostat/web/products-euro-indicators/w/2-18112026-ap" rel="canonical">
    Euro indicators
    {EXCLUDING_ENERGY_SECTION}
    {EXCLUDING_ENERGY_LABEL} 2.3
    """
    stored = register_excluding_energy_label(library, page)
    assert stored["passage"]["text"] == EXCLUDING_ENERGY_LABEL
    assert stored["document"]["text_stored"] is False
    assert stored["october_2026"] == "exclu"
    assert stored["series_unchanged"] is True
    knowledge = CoreKnowledge(governance, library=library)
    imported = import_candidates(knowledge, load_theme_rules())
    for key in (
        "ck.inflation.non_energy_components_label",
        "ck.inflation.biens_hors_energie_label",
    ):
        evidence = knowledge.attach_evidence(
            key,
            actor="investigation",
            evidence_kind="passage",
            target_id=stored["passage"]["passage_id"],
            role="contexte",
        )
        assert evidence["role"] == "contexte"
        assert key in imported["created"]
        assert knowledge.items[key]["status"] == "candidate"
    with pytest.raises(AssetError) as error:
        register_excluding_energy_label(library, page.replace(EXCLUDING_ENERGY_LABEL, "autre libellé"))
    assert error.value.code == INSUFFICIENT_DATA


def test_a_release_without_the_sentence_is_refused():
    governance = Governance(Clock(datetime(2026, 11, 25, 9, 0, tzinfo=timezone.utc)))
    register_institutional_sources(governance)
    library = ResearchLibrary(governance)
    with pytest.raises(AssetError) as error:
        register_classification_release(library, _PAGE.replace(SENTENCE, "no announcement"))
    assert error.value.code == INSUFFICIENT_DATA
