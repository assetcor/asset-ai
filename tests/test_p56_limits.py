"""Partie 5.6 — pièges et limites vers l'enveloppe AQE."""

from datetime import date, datetime, timezone

from asset_ia.aqe.engine import Engine
from asset_ia.akb.knowledge.store import CoreKnowledge
from asset_ia.akb.library.catalog import register_first_sources
from asset_ia.akb.library.store import ResearchLibrary
from asset_ia.clock import Clock
from asset_ia.errors import PRECONDITION_FAILED
from asset_ia.governance import Governance


START = datetime(2026, 11, 18, 10, 0, tzinfo=timezone.utc)
METHOD = "aqe.placeholder.identity"
KEY = "ck.aqe.placeholder_identity"
TRAP = "ck.aqe.identity_equilibrium_trap"
ALT = "ck.aqe.placeholder_fallback"


def _world():
    gov = Governance(Clock(START))
    register_first_sources(gov)
    library = ResearchLibrary(gov)
    knowledge = CoreKnowledge(gov, library=library)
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


def _method(knowledge, document, **payload):
    fields = {
        "method_id": METHOD,
        "method_version": "0.1",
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
        uncertainties="Aucun contenu économique.",
        type_payload=fields,
    )
    _prove(knowledge, item, document)
    return item


def _inputs():
    return {
        "object_id": "doc-2026-000123",
        "version": "1",
        "as_of": "2026-11-16T00:00:00Z",
        "value": "1.25",
        "unit": "1",
    }


def _compute(knowledge):
    return Engine(knowledge.governance, knowledge=knowledge).compute(
        method_id=METHOD,
        task_id="task-0041",
        inputs=_inputs(),
    )


def test_k05_linked_limit_appears_in_warnings_with_key():
    knowledge, document = _world()
    method = _method(knowledge, document)
    trap = knowledge.create_item(
        actor="investigation",
        canonical_key=TRAP,
        item_type="limite",
        nature="connaissance_reutilisable",
        title_fr="Régression sur un équilibre",
        title_en="Regression on an equilibrium",
        statement="Une régression prix-quantité sur un équilibre n'identifie pas l'élasticité.",
        limits="Piège de test ; pas un chiffre.",
    )
    _prove(knowledge, trap, document)
    knowledge.add_relation(
        actor="investigation",
        from_item=method["canonical_key"],
        to_item=trap["canonical_key"],
        relation="uses",
        note="K05 liée à la méthode.",
    )
    envelope = _compute(knowledge)
    assert any(TRAP in item and "équilibre" in item for item in envelope["warnings"])
    assert envelope["result"]["value"] == "1.25"


def test_method_limits_and_uncertainties_are_in_limitations():
    knowledge, document = _world()
    _method(knowledge, document)
    envelope = _compute(knowledge)
    joined = " ".join(envelope["limitations"])
    assert "pas un calcul économique" in joined
    assert "Aucun contenu économique" in joined


def test_when_not_to_use_string_is_a_warning():
    knowledge, document = _world()
    _method(
        knowledge,
        document,
        when_not_to_use=["régression prix-quantité sur points d'équilibre"],
    )
    envelope = _compute(knowledge)
    assert any("équilibre" in item for item in envelope["warnings"])


def test_when_not_to_use_moyenne_goes_to_limitations():
    knowledge, document = _world()
    _method(
        knowledge,
        document,
        when_not_to_use=[
            {
                "text": "usage hors squelette",
                "gravity": "moyenne",
            }
        ],
    )
    envelope = _compute(knowledge)
    assert any("usage hors squelette" in item for item in envelope["limitations"])


def test_when_not_to_use_critique_blocks():
    knowledge, document = _world()
    _method(
        knowledge,
        document,
        when_not_to_use=[
            {
                "text": "tout calcul économique",
                "gravity": "critique",
            }
        ],
    )
    envelope = _compute(knowledge)
    assert envelope["error"]["code"] == PRECONDITION_FAILED
    assert "tout calcul économique" in envelope["error"]["cause"]


def test_alternative_to_appears_in_envelope():
    knowledge, document = _world()
    method = _method(knowledge, document)
    alt = knowledge.create_item(
        actor="investigation",
        canonical_key=ALT,
        item_type="methode",
        nature="connaissance_reutilisable",
        title_fr="Repli de test",
        title_en="Test fallback",
        statement="Méthode de repli documentée, non exécutée ici.",
        limits="Pas un calcul économique.",
        type_payload={"method_id": "aqe.placeholder.unused", "method_version": "0.1"},
    )
    _prove(knowledge, alt, document)
    knowledge.add_relation(
        actor="investigation",
        from_item=method["canonical_key"],
        to_item=alt["canonical_key"],
        relation="alternative_to",
        note="si le squelette ne s'applique pas",
    )
    envelope = _compute(knowledge)
    assert any(
        item["method_id"] == "aqe.placeholder.unused"
        and "squelette" in item["reason"]
        for item in envelope["alternatives"]
    )


def test_testable_assumptions_are_unverified_in_envelope():
    knowledge, document = _world()
    _method(
        knowledge,
        document,
        testable_assumptions=["La grandeur est strictement positive."],
    )
    envelope = _compute(knowledge)
    assert envelope["assumptions"][0]["text"] == "La grandeur est strictement positive."
    assert envelope["assumptions"][0]["verified"] is False
