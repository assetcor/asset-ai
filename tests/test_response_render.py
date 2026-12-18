from datetime import date, datetime, timezone

from asset_ia.akb.knowledge.review import packet_digest, review_packet
from asset_ia.akb.knowledge.store import CHECKLIST_KEYS, CoreKnowledge
from asset_ia.akb.library.catalog import register_first_sources
from asset_ia.akb.library.store import ResearchLibrary
from asset_ia.clock import Clock, iso_utc
from asset_ia.envelope import build_envelope
from asset_ia.errors import INPUT_INVALID, PRECONDITION_FAILED, AssetError
from asset_ia.governance import Governance
from asset_ia.ids import new_object_id
from asset_ia.loop import AssetIA
from asset_ia.messages import build_message
from asset_ia.response.render import render


START = datetime(2026, 11, 17, 21, 0, tzinfo=timezone.utc)


def _world():
    gov = Governance(Clock(START))
    register_first_sources(gov)
    library = ResearchLibrary(gov)
    knowledge = CoreKnowledge(gov, library=library)
    document = library.create_document(
        actor="source_adapter",
        source_id="crossref",
        title="Manual",
        language="en",
        published_on=date(2026, 1, 15),
        version_published_on=date(2026, 1, 15),
        license_class="libre",
        doc_type="article_revu",
    )
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport des variations relatives quantité et prix.",
        limits="Pas une constante universelle.",
    )
    knowledge.attach_evidence(
        item["canonical_key"],
        actor="investigation",
        evidence_kind="document",
        target_id=document["document_id"],
        target_version=document["current_version_id"],
        role="definition",
    )
    return AssetIA(library=library, knowledge=knowledge), item


def _envelope():
    return build_envelope(
        method_id="aqe.placeholder.identity",
        method_version="0.1",
        inputs_used=[
            {
                "object_id": "doc-2026-000123",
                "version": "1",
                "as_of": "2026-11-16T00:00:00Z",
            }
        ],
        assumptions=[],
        checks=[],
        warnings=[],
        limitations=[],
        alternatives=[],
        robustness={},
        confidence_status={"status": "non_calculable", "components": {}},
        run_id="run-20261117-000001",
        task_id="task-202611170001",
        data_class="interne",
        result={"value": "1.25", "unit": "1"},
    )


def _msg(system, payload):
    return build_message(
        message_type="response.render.request",
        message_id=new_object_id("msg-", now=system.clock.now()),
        task_id="task-0041",
        sent_at=iso_utc(system.clock.now()),
        sender="response",
        payload=payload,
    )


def test_candidate_is_not_a_fact_and_shows_version():
    system, item = _world()
    rendered = render(
        system.knowledge,
        citations=[item["canonical_key"]],
        actor="response",
        template="concept",
    )
    assert rendered["citations"][0]["as_fact"] is False
    assert "non validée" in rendered["html"]
    assert "v1.0" in rendered["html"]
    assert "Pas une constante universelle." in rendered["html"]


def test_figures_come_only_from_envelopes():
    system, item = _world()
    knowledge = system.knowledge
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    knowledge.decide_review(
        item["canonical_key"],
        actor="validation",
        decision="valider",
        checklist={key: True for key in CHECKLIST_KEYS},
        packet_hash=packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation")),
    )
    rendered = render(
        knowledge,
        citations=[item["canonical_key"]],
        envelopes=[_envelope()],
        actor="response",
        template="quantitative",
    )
    assert "1.25" in rendered["html"]
    assert rendered["figures"][0]["value"] == "1.25"
    assert rendered["figures"][0]["run_id"] == "run-20261117-000001"
    assert "axe distinct du statut de connaissance" in rendered["html"]
    assert "décrit le calcul de l'enveloppe" in rendered["html"]


def test_claim_number_outside_envelope_is_refused():
    system, item = _world()
    try:
        render(
            system.knowledge,
            citations=[item["canonical_key"]],
            envelopes=[_envelope()],
            claims=["la médiane est 73"],
            actor="response",
            template="quantitative",
        )
    except AssetError as error:
        assert error.code == INPUT_INVALID
        assert "enveloppe" in error.cause.lower()
    else:
        raise AssertionError("chiffre hors enveloppe accepté")


def test_quantitative_without_envelope_is_refused():
    system, item = _world()
    try:
        render(
            system.knowledge,
            citations=[item["canonical_key"]],
            actor="response",
            template="quantitative",
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
    else:
        raise AssertionError("gabarit quantitatif sans enveloppe accepté")


def test_render_message_injects_envelope():
    system, item = _world()
    reply = system.handle(
        _msg(
            system,
            {
                "citations": [item["canonical_key"]],
                "template": "quantitative",
                "envelopes": [_envelope()],
            },
        )
    )
    assert reply["message_type"] == "response.render.result"
    assert "1.25" in reply["payload"]["html"]
    assert reply["payload"]["figures"][0]["unit"] == "1"
