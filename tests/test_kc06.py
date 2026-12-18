"""KC-06 : le minimum de sources vient d'ADR-0019."""

from datetime import date, datetime, timezone

import pytest

from asset_ia.akb.knowledge.review import packet_digest, review_packet
from asset_ia.akb.knowledge.store import CHECKLIST_KEYS, CoreKnowledge
from asset_ia.akb.library.catalog import register_first_sources, register_institutional_sources
from asset_ia.akb.library.store import ResearchLibrary
from asset_ia.clock import Clock
from asset_ia.errors import INSUFFICIENT_DATA, AssetError
from asset_ia.governance import Governance


def _knowledge():
    gov = Governance(Clock(datetime(2026, 11, 25, 9, 0, tzinfo=timezone.utc)))
    register_first_sources(gov)
    register_institutional_sources(gov)
    library = ResearchLibrary(gov)
    return CoreKnowledge(gov, library=library), library


def _document(library, source_id):
    return library.create_document(
        actor="source_adapter",
        source_id=source_id,
        title="Note",
        language="en",
        published_on=date(2026, 1, 15),
        version_published_on=date(2026, 1, 15),
        license_class="libre",
        doc_type="article_revu",
    )


def _validate(knowledge, key):
    knowledge.submit_review(key, actor="investigation")
    return knowledge.decide_review(
        key,
        actor="validation",
        decision="valider",
        checklist={item: True for item in CHECKLIST_KEYS},
        packet_hash=packet_digest(review_packet(knowledge, key, actor="validation")),
    )


def test_a_light_definition_needs_one_source():
    knowledge, library = _knowledge()
    document = _document(library, "crossref")
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport des variations relatives.",
    )
    knowledge.attach_evidence(
        item["canonical_key"],
        actor="investigation",
        evidence_kind="document",
        target_id=document["document_id"],
        target_version=document["current_version_id"],
        role="definition",
    )
    assert _validate(knowledge, item["canonical_key"])["status"] == "validated"


def test_a_standard_fiche_without_a_verified_method_needs_two_sources():
    knowledge, library = _knowledge()
    first = _document(library, "crossref")
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.limit.one_source",
        item_type="limite",
        nature="connaissance_reutilisable",
        title_fr="Limite à une source",
        title_en="One-source limit",
        statement="Une limite sans seconde source.",
        limits="Exemple.",
    )
    knowledge.attach_evidence(
        item["canonical_key"],
        actor="investigation",
        evidence_kind="document",
        target_id=first["document_id"],
        target_version=first["current_version_id"],
        role="soutient",
    )
    with pytest.raises(AssetError) as caught:
        _validate(knowledge, item["canonical_key"])
    assert caught.value.code == INSUFFICIENT_DATA


def test_a_dated_parameter_needs_a_primary_source():
    knowledge, library = _knowledge()
    secondary = _document(library, "crossref")
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.inflation.parameter",
        item_type="parametre_date",
        nature="connaissance_reutilisable",
        title_fr="Paramètre",
        title_en="Parameter",
        statement="Paramètre de test.",
        limits="Test.",
        scope={"jurisdiction": "test"},
        expires_on="2026-12-31",
    )
    knowledge.attach_evidence(
        item["canonical_key"],
        actor="investigation",
        evidence_kind="document",
        target_id=secondary["document_id"],
        target_version=secondary["current_version_id"],
        role="calcul",
    )
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    with pytest.raises(AssetError) as caught:
        knowledge.decide_review(
            item["canonical_key"],
            actor="validation",
            decision="valider",
            checklist={name: True for name in CHECKLIST_KEYS},
        )
    assert caught.value.code == INSUFFICIENT_DATA
    knowledge.decide_review(
        item["canonical_key"],
        actor="validation",
        decision="complements",
        checklist={name: False for name in CHECKLIST_KEYS},
        packet_hash=packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation")),
    )
    primary = _document(library, "eurostat")
    knowledge.attach_evidence(
        item["canonical_key"],
        actor="investigation",
        evidence_kind="document",
        target_id=primary["document_id"],
        target_version=primary["current_version_id"],
        role="calcul",
    )
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    decided = knowledge.decide_review(
        item["canonical_key"],
        actor="validation",
        decision="valider",
        checklist={name: True for name in CHECKLIST_KEYS},
        packet_hash=packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation")),
    )
    assert decided["status"] == "validated"


def test_two_targets_from_one_source_are_not_enough_for_the_strong_level():
    knowledge, library = _knowledge()
    first = _document(library, "eurostat")
    second = _document(library, "eurostat")
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.inflation.one_institution",
        item_type="limite",
        nature="connaissance_reutilisable",
        title_fr="Une institution",
        title_en="One institution",
        statement="Deux documents, une source.",
        limits="Test.",
        validation_level="fort",
    )
    first_link = knowledge.attach_evidence(
        item["canonical_key"],
        actor="investigation",
        evidence_kind="document",
        target_id=first["document_id"],
        role="soutient",
    )
    knowledge.attach_evidence(
        item["canonical_key"],
        actor="investigation",
        evidence_kind="document",
        target_id=second["document_id"],
        role="soutient",
    )
    assert first_link["source_id"] == "eurostat"
    with pytest.raises(AssetError) as caught:
        _validate(knowledge, item["canonical_key"])
    assert caught.value.code == INSUFFICIENT_DATA
    knowledge.decide_review(
        item["canonical_key"],
        actor="validation",
        decision="complements",
        checklist={name: False for name in CHECKLIST_KEYS},
        packet_hash=packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation")),
    )
    other = _document(library, "ecb")
    knowledge.attach_evidence(
        item["canonical_key"],
        actor="investigation",
        evidence_kind="document",
        target_id=other["document_id"],
        role="soutient",
    )
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    decided = knowledge.decide_review(
        item["canonical_key"],
        actor="validation",
        decision="valider",
        checklist={name: True for name in CHECKLIST_KEYS},
        packet_hash=packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation")),
    )
    assert decided["status"] == "validated"
