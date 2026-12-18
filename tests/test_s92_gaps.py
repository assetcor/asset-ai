"""S9.2 — lacunes du premier rapport Research. Thème B amendé ; rien n'est validé."""

from pathlib import Path

from asset_ia.akb.knowledge.store import CoreKnowledge
from asset_ia.akb.library.store import ResearchLibrary
from asset_ia.clock import Clock
from asset_ia.governance.store import Governance
from asset_ia.product.gaps import CRITICAL_TYPES, inventory, load_theme


def test_theme_file_is_family_b_pilot_amended():
    theme = load_theme()
    assert theme["family"] == "B"
    assert "alimentation-alcool-tabac" in theme["question"]
    assert "biens industriels hors énergie" in theme["question"]
    assert "zone euro" in theme["question"]
    assert theme["client"] == "aucun, pilote"
    assert theme["period_start"] == "2025-01-01"
    assert theme["period_end"] == "2026-09-30"
    assert theme["causality"] == "aucune causalité affirmée"
    assert theme["register_mode"] == "descriptif"
    assert theme["data_deposit"]["http"] is False
    assert theme["aqe_control"]["expected_gap"] == "arrondi uniquement"
    assert theme["components"]["biens_hors_energie"]["excludes"] == ["energie", "services"]
    assert "services" in theme["components"]["ipch_hors_energie"]["formula"]


def test_inventory_counts_from_stores_and_does_not_write():
    clock = Clock()
    gov = Governance(clock)
    knowledge = CoreKnowledge(gov)
    library = ResearchLibrary(gov, files_root=Path("."))
    before_items = dict(knowledge.items)
    before_docs = dict(library.documents)
    report = inventory(knowledge=knowledge, library=library)
    assert report["theme"]["family"] == "B"
    assert report["knowledge"]["validated_critical"] == 0
    assert report["knowledge"]["items_total"] == 0
    assert report["library"]["documents"] == 0
    assert "theme_undecided" not in report["gaps"]
    assert "validated_critical_missing" in report["gaps"]
    assert "corpus_empty" in report["gaps"]
    assert "family_fiches_missing" in report["gaps"]
    assert knowledge.items == before_items
    assert library.documents == before_docs
    for item_type in CRITICAL_TYPES:
        assert report["knowledge"]["validated_by_type"][item_type] == 0


def test_inventory_does_not_treat_candidate_as_ready():
    clock = Clock()
    gov = Governance(clock)
    knowledge = CoreKnowledge(gov)
    knowledge.create_item(
        actor="investigation",
        canonical_key="ck.s92.fixture_definition",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Définition de test S9.2",
        title_en="S9.2 test definition",
        statement="Fiche candidate de test, pas une connaissance validée.",
    )
    report = inventory(knowledge=knowledge, library=None)
    assert report["knowledge"]["items_total"] == 1
    assert report["knowledge"]["validated_critical"] == 0
    assert "validated_critical_missing" in report["gaps"]
    assert knowledge.items["ck.s92.fixture_definition"]["status"] == "candidate"
