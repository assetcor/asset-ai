"""L'import du premier rapport reste candidate."""

import hashlib
from datetime import datetime, timezone
from pathlib import Path

import pytest

from asset_ia.aqe.engine import Engine
from asset_ia.aqe.golden import guard_validation, run_declared, run_shared
from asset_ia.akb.knowledge.store import CoreKnowledge
from asset_ia.akb.library.catalog import register_institutional_sources
from asset_ia.akb.library.store import ResearchLibrary
from asset_ia.clock import Clock
from asset_ia.errors import PRECONDITION_FAILED, AssetError
from asset_ia.governance import Governance
from asset_ia.product.hicp_import import (
    THEME_ONLY,
    import_candidates,
    knowledge_payloads,
    link_imported_evidence,
    load_theme_rules,
    theme_only_status,
)
from asset_ia.product.hicp_glossary import register_glossary
from asset_ia.product.hicp_manual import ingest_manual
from tests.test_library_pdf import render_pdf


def test_theme_rules_import_as_candidate_and_the_dated_fiche_stays_out():
    knowledge = CoreKnowledge(Governance(Clock(datetime(2026, 11, 25, 9, 0, tzinfo=timezone.utc))))
    fiches = load_theme_rules()
    fiches.append(
        {
            "canonical_key": "ck.inflation.ea_energy_aat_neig_services_2025_2026",
            "item_type": "parametre_date",
            "nature": "connaissance_reutilisable",
            "title_fr": "Contributions IPCH",
            "title_en": "HICP contributions",
            "statement": "Millésime épinglé.",
            "limits": "Date d'expiration absente.",
            "scope": {"period": "2025-01/2026-09"},
        }
    )
    result = import_candidates(knowledge, fiches)
    assert result["fiches_validated"] == []
    assert "ck.inflation.cutoff_september_2026" in result["created"]
    assert result["blocked"] == [
        {
            "canonical_key": "ck.inflation.ea_energy_aat_neig_services_2025_2026",
            "block": "expires_on absent",
        }
    ]
    assert all(
        knowledge.items[key]["status"] == "candidate" for key in result["created"]
    )
    stored = knowledge.versions["ck.inflation.no_causality-v1.0"]["statement"]
    assert stored == "aucune causalité affirmée"


def test_definition_and_method_import_and_the_dated_fiche_stays_out():
    knowledge = CoreKnowledge(Governance(Clock(datetime(2026, 11, 25, 9, 0, tzinfo=timezone.utc))))
    result = import_candidates(knowledge, knowledge_payloads())
    assert result["fiches_validated"] == []
    assert result["created"] == [
        "ck.inflation.hicp_euro_area",
        "ck.inflation.contribution_to_hicp",
    ]
    assert result["blocked"][0]["block"] == "expires_on absent"
    version = knowledge.versions["ck.inflation.contribution_to_hicp-v1.0"]
    assert version["type_payload"]["method_id"] == "f14.hicp.annual_contribution"
    assert version["type_payload"]["differential"]["hash"] == (
        "9422b9025307230551762435ffbf1f2bb87dca44f0fee024ea3afd49954f2869"
    )
    assert knowledge.items["ck.inflation.contribution_to_hicp"]["status"] == "candidate"
    report = run_declared(
        Engine(knowledge.governance, knowledge=knowledge),
        knowledge,
        "ck.inflation.contribution_to_hicp",
    )
    assert report[0]["passed"] is True
    shared = run_shared(
        Engine(knowledge.governance, knowledge=knowledge),
        "f14.hicp.annual_contribution",
    )
    assert shared[0]["passed"] is True
    register_institutional_sources(knowledge.governance)
    library = ResearchLibrary(knowledge.governance)
    knowledge.library = library
    manual = ingest_manual(
        library,
        render_pdf("HICP"),
        """
        <html lang="en-GB">
        <meta property="og:title" content="Harmonised Index of Consumer Prices (HICP) Methodological manual – 2024 edition">
        <meta property="og:book:release_date" content="2024-02-28T10:00:00Z">
        <meta property="og:book:author" content="Eurostat">
        <span>doi:</span> 10.2785/055028
        """,
    )
    assert manual["published_on"] == "2024-02-28"
    glossary = register_glossary(
        library,
        """
        <html lang="en">
        <meta property="article:published_time" content="2026-03-09">
        <meta property="og:title" content="ECB glossary">
        <meta name="author" content="European Central Bank">
        <link rel="canonical" href="https://www.ecb.europa.eu/services/glossary/html/act4h.en.html">
        """,
    )
    assert glossary["text_stored"] is False
    linked = link_imported_evidence(knowledge, manual, glossary)
    assert linked["fiches_validated"] == []
    assert len(linked["linked"]) == 3
    authors = {tuple(row["authors"]) for row in knowledge.evidence.values() if row["evidence_kind"] == "document"}
    assert authors == {("Eurostat",), ("European Central Bank",)}
    assert knowledge.items["ck.inflation.hicp_euro_area"]["status"] == "candidate"
    assert knowledge.items["ck.inflation.contribution_to_hicp"]["status"] == "candidate"


def test_a_changed_differential_file_blocks_validation(tmp_path: Path):
    pinned = tmp_path / "sd" / "controle_differentiel_2026-11-25.json"
    pinned.parent.mkdir()
    pinned.write_text('{"formula":"ribe_8_42"}\n', encoding="utf-8")
    digest = hashlib.sha256(pinned.read_bytes()).hexdigest()
    knowledge = CoreKnowledge(Governance(Clock(datetime(2026, 11, 25, 9, 0, tzinfo=timezone.utc))))
    knowledge.create_item(
        actor="investigation",
        canonical_key="ck.inflation.contribution_to_hicp",
        item_type="methode",
        nature="connaissance_reutilisable",
        title_fr="Contribution",
        title_en="Contribution",
        statement="La contribution publiée est recalculée par l'AQE.",
        limits="Pas de soustraction improvisée.",
        type_payload={"differential": {"path": "sd/controle_differentiel_2026-11-25.json", "hash": digest}},
        status="candidate",
    )
    with pytest.raises(AssetError) as missing:
        guard_validation(knowledge, "ck.inflation.contribution_to_hicp")
    assert missing.value.code == PRECONDITION_FAILED
    knowledge.corpus_root = tmp_path
    guard_validation(knowledge, "ck.inflation.contribution_to_hicp")
    pinned.write_text('{"formula":"autre"}\n', encoding="utf-8")
    with pytest.raises(AssetError) as changed:
        guard_validation(knowledge, "ck.inflation.contribution_to_hicp")
    assert changed.value.code == PRECONDITION_FAILED
    assert knowledge.items["ck.inflation.contribution_to_hicp"]["status"] == "candidate"


def test_theme_only_rules_stay_candidate_without_invented_evidence():
    knowledge = CoreKnowledge(Governance(Clock(datetime(2026, 11, 25, 9, 0, tzinfo=timezone.utc))))
    imported = import_candidates(knowledge, load_theme_rules())
    assert THEME_ONLY <= set(imported["created"])
    status = theme_only_status(knowledge)
    assert status["fiches_validated"] == []
    assert {row["canonical_key"] for row in status["theme_only"]} == THEME_ONLY
    assert all(row["evidence"] == [] for row in status["theme_only"])
    knowledge.attach_evidence(
        "ck.inflation.no_causality",
        actor="investigation",
        evidence_kind="methode_aqe",
        target_id="f14.hicp.annual_contribution",
        role="soutient",
    )
    with pytest.raises(AssetError) as error:
        theme_only_status(knowledge)
    assert error.value.code == PRECONDITION_FAILED


def test_import_refuses_a_validated_status():
    knowledge = CoreKnowledge(Governance(Clock(datetime(2026, 11, 25, 9, 0, tzinfo=timezone.utc))))
    fiche = load_theme_rules()[0]
    fiche["status"] = "validated"
    with pytest.raises(AssetError) as caught:
        import_candidates(knowledge, [fiche])
    assert caught.value.code == PRECONDITION_FAILED
