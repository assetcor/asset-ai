"""Partie 5.8 — propagation des changements AQE ↔ fiche."""

from copy import deepcopy
from dataclasses import replace
from datetime import date, datetime, timezone
from pathlib import Path

from asset_ia.aqe.engine import Engine
from asset_ia.aqe.golden import case_hash
from asset_ia.aqe.propagate import publish_method_version
from asset_ia.aqe.registry import default_registry
from asset_ia.akb.knowledge.review import packet_digest, review_packet
from asset_ia.akb.knowledge.store import CHECKLIST_KEYS, CoreKnowledge
from asset_ia.akb.library.catalog import register_first_sources, register_institutional_sources
from asset_ia.akb.library.store import ResearchLibrary
from asset_ia.clock import Clock
from asset_ia.governance import Governance


START = datetime(2026, 11, 18, 10, 0, tzinfo=timezone.utc)
METHOD = "aqe.placeholder.identity"
KEY = "ck.aqe.placeholder_identity"
GOLDEN = "aqe/tests/golden/aqe.placeholder.identity.json"
PARAM = "ck.aqe.test_vintage"


def _world():
    gov = Governance(Clock(START))
    register_first_sources(gov)
    library = ResearchLibrary(gov)
    knowledge = CoreKnowledge(gov, library=library)
    knowledge.aqe_registry = default_registry().clone()
    document = library.create_document(
        actor="source_adapter",
        source_id="crossref",
        title="Identity manual",
        language="en",
        published_on=date(2026, 1, 15),
        version_published_on=date(2026, 1, 15),
        license_class="libre",
        doc_type="article_revu",
    )
    return knowledge, document


def _prove(knowledge, item, document):
    knowledge.attach_evidence(
        item["canonical_key"],
        actor="investigation",
        evidence_kind="document",
        target_id=document["document_id"],
        target_version=document["current_version_id"],
        role="calcul",
    )


def _validate(knowledge, item_id):
    knowledge.submit_review(item_id, actor="investigation")
    knowledge.decide_review(
        item_id,
        actor="validation",
        decision="valider",
        checklist={key: True for key in CHECKLIST_KEYS},
        packet_hash=packet_digest(review_packet(knowledge, item_id, actor="validation")),
    )


def _inputs():
    return {
        "object_id": "doc-2026-000123",
        "version": "1",
        "as_of": "2026-11-16T00:00:00Z",
        "value": "1.25",
        "unit": "1",
    }


def _compute(knowledge):
    return Engine(
        knowledge.governance,
        knowledge=knowledge,
        registry=knowledge.aqe_registry,
    ).compute(
        method_id=METHOD,
        task_id="task-0041",
        inputs=_inputs(),
    )


def _method(knowledge, document, **payload):
    fields = {
        "method_id": METHOD,
        "method_version": "0.1",
        "golden_tests": [{"path": GOLDEN, "hash": case_hash(Path(GOLDEN))}],
    }
    fields.update(payload)
    item = knowledge.create_item(
        actor="investigation",
        canonical_key=KEY,
        item_type="methode",
        nature="connaissance_reutilisable",
        title_fr="Identité de test",
        title_en="Test identity",
        statement="Renvoie l'entrée sans la transformer.",
        limits="Méthode de test, pas un calcul économique.",
        type_payload=fields,
    )
    _prove(knowledge, item, document)
    return item


def test_revise_updates_correspondence_and_reruns_golden():
    knowledge, document = _world()
    item = _method(knowledge, document)
    _validate(knowledge, item["canonical_key"])
    envelope = _compute(knowledge)
    assert knowledge.aqe_registry.correspondence(METHOD)["ck_version"] == "v1.0"
    knowledge.revise_item(
        item["canonical_key"],
        actor="investigation",
        statement="Renvoie l'entrée ; révision de libellé.",
        change_reason="Précision.",
        packet_hash=packet_digest(
            review_packet(knowledge, item["canonical_key"], actor="validation")
        ),
    )
    row = knowledge.aqe_registry.correspondence(METHOD)
    assert row["ck_key"] == KEY
    assert row["ck_version"] == "v2.0"
    assert knowledge.aqe_registry.get(METHOD).implementation_status == "verifie"
    assert envelope["knowledge_ref"]["version"] == "v1.0"


def test_major_method_version_opens_fiche_review():
    knowledge, document = _world()
    item = _method(knowledge, document)
    _validate(knowledge, item["canonical_key"])
    current = knowledge.aqe_registry.get(METHOD)
    publish_method_version(knowledge.aqe_registry, replace(current, method_version="1.0"), knowledge)
    assert knowledge.items[KEY]["status"] == "under_review"
    assert any(row["trigger"] == "method_version_changed" for row in knowledge.queue.values())


def test_contested_fiche_warns_without_rewriting_old_envelope():
    knowledge, document = _world()
    item = _method(knowledge, document)
    _validate(knowledge, item["canonical_key"])
    first = deepcopy(_compute(knowledge))
    knowledge.contest(
        item["canonical_key"],
        actor="validation",
        reason="Source contradictoire datée.",
        packet_hash=packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation")),
    )
    second = _compute(knowledge)
    assert first["knowledge_ref"]["status_at_run"] == "validated"
    assert first["result"]["value"] == "1.25"
    assert second["knowledge_ref"]["status_at_run"] == "contested"
    assert any("non validée" in item or "contest" in item for item in second["warnings"])
    assert first["knowledge_ref"]["status_at_run"] == "validated"


def test_revised_constant_does_not_mutate_old_envelope():
    knowledge, document = _world()
    method = _method(knowledge, document)
    param = knowledge.create_item(
        actor="investigation",
        canonical_key=PARAM,
        item_type="parametre_date",
        nature="connaissance_reutilisable",
        title_fr="Millésime de test",
        title_en="Test vintage",
        statement="Constante datée de test ; aucune valeur économique n'est publiée ici.",
        limits="Paramètre de test.",
        scope={"jurisdiction": "test"},
        expires_on="2026-12-31",
    )
    register_institutional_sources(knowledge.governance)
    primary = knowledge.library.create_document(
        actor="source_adapter",
        source_id="eurostat",
        title="Eurostat release",
        language="en",
        published_on=date(2026, 1, 15),
        version_published_on=date(2026, 1, 15),
        license_class="libre",
        doc_type="article_revu",
    )
    _prove(knowledge, param, primary)
    knowledge.add_relation(
        actor="investigation",
        from_item=method["canonical_key"],
        to_item=param["canonical_key"],
        relation="depends_on",
        note="La méthode dépend du paramètre daté.",
    )
    _validate(knowledge, param["canonical_key"])
    _validate(knowledge, method["canonical_key"])
    first = deepcopy(_compute(knowledge))
    knowledge.revise_item(
        param["canonical_key"],
        actor="investigation",
        statement="Constante datée de test ; millésime révisé sans chiffre économique.",
        change_reason="Nouvelle source primaire.",
        packet_hash=packet_digest(
            review_packet(knowledge, param["canonical_key"], actor="validation")
        ),
    )
    assert first["parameters_used"][0]["version"] == "v1.0"
    assert knowledge.versions[knowledge.items[PARAM]["current_version_id"]]["version_label"] == "v2.0"
