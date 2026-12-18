"""Parcours B — calcul d'élasticité-prix. Guide partie 4."""

from datetime import date, datetime, timezone
from decimal import Decimal

from asset_ia.akb.knowledge.review import packet_digest, review_packet
from asset_ia.akb.knowledge.store import CHECKLIST_KEYS, CoreKnowledge
from asset_ia.akb.library.catalog import register_first_sources
from asset_ia.akb.library.store import ResearchLibrary
from asset_ia.clock import Clock
from asset_ia.errors import INSUFFICIENT_DATA, INPUT_INVALID, PRECONDITION_FAILED, AssetError
from asset_ia.governance.store import Governance
from asset_ia.ids import new_object_id
from asset_ia.loop import AssetIA
from asset_ia.messages import build_message


START = datetime(2026, 11, 18, 10, 0, tzinfo=timezone.utc)
METHOD_KEY = "ck.aqe.f13_elasticity_arc"
SOURCE_ID = "fixture_elasticity"


def _system():
    gov = Governance(Clock(START), allow_test_sources=True)
    register_first_sources(gov)
    gov.register_source(
        actor="orchestrator",
        source_id=SOURCE_ID,
        name="Fixture elasticite parcours B",
        provider_kind="donnees",
        tier=3,
        access_method="manuel",
        auth_required=False,
        key_ref=None,
        rate_limit_note="jeu de test ; pas d'HTTP",
        license_class="interne",
        terms_checked_on=date(2026, 11, 18),
        is_test=True,
    )
    library = ResearchLibrary(gov)
    knowledge = CoreKnowledge(gov, library=library)
    document = library.create_document(
        actor="source_adapter",
        source_id="crossref",
        title="Notes on elasticity identification",
        language="en",
        published_on=date(2026, 1, 15),
        version_published_on=date(2026, 1, 15),
        license_class="libre",
        doc_type="article_revu",
    )
    item = knowledge.create_item(
        actor="investigation",
        canonical_key=METHOD_KEY,
        item_type="methode",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix d'arc sous variation exogène",
        title_en="Arc price elasticity under exogenous variation",
        statement="Élasticité d'arc (point milieu) si la variation de prix est exogène.",
        limits="Pas d'OLS sur un équilibre. Pas de 2SLS tant que F10.6 IV n'est pas branché.",
        type_payload={"method_id": "f13.elasticity.arc", "method_version": "0.1"},
    )
    knowledge.attach_evidence(
        item["canonical_key"],
        actor="investigation",
        evidence_kind="document",
        target_id=document["document_id"],
        target_version=document["current_version_id"],
        role="definition",
    )
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    knowledge.decide_review(
        item["canonical_key"],
        actor="validation",
        decision="valider",
        checklist={key: True for key in CHECKLIST_KEYS},
        packet_hash=packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation")),
    )
    return AssetIA(library=library, knowledge=knowledge)


def _ask(system, compute):
    return system.handle(
        build_message(
            message_type="orchestrator.task.create",
            message_id=new_object_id("msg-", now=system.clock.now()),
            task_id=new_object_id("task-", now=system.clock.now()),
            sent_at="2026-11-18T10:00:00Z",
            sender="interface",
            payload={
                "mode": "standard",
                "question": "Estime l'elasticite-prix de la demande d'un produit a partir de ces donnees.",
                "compute": compute,
            },
        )
    )


def _snapshot(system):
    return system.source_data.ingest(
        actor="source_data",
        source_id=SOURCE_ID,
        series_ref="PRODUCT.TEST.Q",
        unit="1",
        as_of="2026-11-18T10:00:00Z",
        observations=[
            {"period": "2026-01-01", "value": "100"},
            {"period": "2026-02-01", "value": "80"},
        ],
        quality={"gaps": [], "breaks": [], "treatments": []},
    )


def test_exogenous_arc_from_snapshot_to_rendered_figure():
    system = _system()
    snap = _snapshot(system)
    reply = _ask(
        system,
        {
            "question_kind": "elasticite_prix",
            "inputs": {
                "object_id": snap["snapshot_id"],
                "as_of": snap["as_of"],
                "identification_design": "exogenous",
                "p0": "10",
                "p1": "12",
                "q0": "100",
                "q1": "80",
                "unit": "1",
            },
        },
    )
    payload = reply["payload"]
    envelope = payload["envelope"]
    assert envelope["method_id"] == "f13.elasticity.arc"
    assert envelope["knowledge_ref"]["key"] == METHOD_KEY
    assert envelope["knowledge_ref"]["status_at_run"] == "validated"
    assert Decimal(envelope["result"]["value"]) < 0
    assert payload["check"]["accepted"] is True
    assert payload["manifest_id"].startswith("man-")
    pinned = {item["id"] for item in system.governance.manifests[payload["manifest_id"]]["items"]}
    assert snap["snapshot_id"] in pinned
    assert METHOD_KEY in pinned
    figure = payload["response"]["figures"][0]
    assert figure["value"] == envelope["result"]["value"]
    try:
        from asset_ia.response.render import render

        render(
            system.knowledge,
            citations=[METHOD_KEY],
            actor="response",
            template="quantitative",
            envelopes=[envelope],
            claims=["l'elasticite vaut 99"],
        )
    except AssetError as error:
        assert error.code == INPUT_INVALID
    else:
        raise AssertionError("chiffre hors enveloppe accepté")
    # A-01 : aucun chiffre hors enveloppe AQE.


def test_no_identification_is_unidentified_without_literature_number():
    system = _system()
    snap = _snapshot(system)
    reply = _ask(
        system,
        {
            "question_kind": "elasticite_prix",
            "inputs": {
                "object_id": snap["snapshot_id"],
                "as_of": snap["as_of"],
                "identification_design": "ols_equilibrium",
                "p0": "10",
                "p1": "12",
                "q0": "100",
                "q1": "80",
                "unit": "1",
            },
        },
    )
    payload = reply["payload"]
    assert payload["envelope"]["error"]["code"] == INSUFFICIENT_DATA
    assert payload["response"]["figures"] == []
    assert "non identifi" in payload["response"]["html"]


def test_unknown_method_opens_investigation():
    system = _system()
    snap = _snapshot(system)
    reply = _ask(
        system,
        {
            "method_id": "f13.elasticity.unknown",
            "inputs": {
                "object_id": snap["snapshot_id"],
                "as_of": snap["as_of"],
                "unit": "1",
            },
        },
    )
    assert reply["payload"]["decision"] == "investigation"
    assert reply["payload"]["error"]["code"] == PRECONDITION_FAILED
