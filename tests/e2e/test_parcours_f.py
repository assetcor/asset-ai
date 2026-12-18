"""Parcours F — incidents automatiques. Guide partie 4. L'humain statue ensuite."""

from datetime import date, datetime, timedelta, timezone

from agents.gateway import GatewayRequest, ModelGateway, ObjectInput
from asset_ia.akb.knowledge.review import packet_digest, review_packet
from asset_ia.akb.knowledge.store import CHECKLIST_KEYS, CoreKnowledge
from asset_ia.akb.library.catalog import register_first_sources, register_institutional_sources
from asset_ia.akb.library.store import ResearchLibrary
from asset_ia.akb.library.surveillance import apply_retraction_alert, report_source_health
from asset_ia.clock import Clock
from asset_ia.errors import OUT_OF_DOMAIN, PRECONDITION_FAILED, AssetError
from asset_ia.governance.store import Governance
from asset_ia.ids import new_object_id
from asset_ia.loop import AssetIA


START = datetime(2026, 11, 18, 10, 0, tzinfo=timezone.utc)
DOC = "doc-2026-000123"
PARAM = "ck.policy.test_vintage"
DEFN = "ck.demand.price_elasticity"
METH = "ck.demand.elasticity_method"


def _system():
    gov = Governance(Clock(START))
    register_first_sources(gov)
    gov.register_object(
        actor="source_adapter",
        object_id=DOC,
        object_type="document",
        data_class="public",
        provenance={"author": "adaptateur"},
        version_label="1",
    )
    library = ResearchLibrary(gov)
    knowledge = CoreKnowledge(gov, library=library)
    document = library.create_document(
        actor="source_adapter",
        source_id="crossref",
        title="Manual of demand",
        language="en",
        published_on=date(2026, 1, 15),
        version_published_on=date(2026, 1, 15),
        license_class="libre",
        doc_type="article_revu",
    )
    return AssetIA(library=library, knowledge=knowledge), document


def _prove(knowledge, item, document):
    knowledge.attach_evidence(
        item["canonical_key"],
        actor="investigation",
        evidence_kind="document",
        target_id=document["document_id"],
        target_version=document["current_version_id"],
        role="soutient",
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


def test_retraction_marks_document_and_fiche_for_human_review():
    system, document = _system()
    item = system.knowledge.create_item(
        actor="investigation",
        canonical_key=DEFN,
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de variations relatives quantité et prix.",
    )
    _prove(system.knowledge, item, document)
    _validate(system.knowledge, DEFN)
    apply_retraction_alert(
        system.library,
        actor="surveillance",
        document_id=document["document_id"],
        update_kind="retractation",
        alert_source="crossref",
    )
    digest = packet_digest(review_packet(system.knowledge, DEFN, actor="validation"))
    flagged = system.knowledge.flag_retraction(
        actor="surveillance",
        document_id=document["document_id"],
        packet_hashes={DEFN: digest},
    )
    assert system.library.documents[document["document_id"]]["retraction_status"] == "retractation"
    assert flagged[0]["item_id"] == DEFN
    assert system.knowledge.items[DEFN]["status"] == "under_review"


def test_expired_parameter_enters_revalidation_queue():
    system, _document = _system()
    register_institutional_sources(system.knowledge.governance)
    document = system.library.create_document(
        actor="source_adapter",
        source_id="eurostat",
        title="Eurostat release",
        language="en",
        published_on=date(2026, 1, 15),
        version_published_on=date(2026, 1, 15),
        license_class="libre",
        doc_type="article_revu",
    )
    item = system.knowledge.create_item(
        actor="investigation",
        canonical_key=PARAM,
        item_type="parametre_date",
        nature="connaissance_reutilisable",
        title_fr="Millésime de test",
        title_en="Test vintage",
        statement="Constante datée de test ; aucune valeur économique n'est publiée ici.",
        limits="Parcours F.",
        scope={"jurisdiction": "test"},
        expires_on="2026-11-16",
    )
    _prove(system.knowledge, item, document)
    _validate(system.knowledge, PARAM)
    digest = packet_digest(review_packet(system.knowledge, PARAM, actor="validation"))
    queued = system.knowledge.scan_expiries(
        actor="surveillance",
        packet_hashes={PARAM: digest},
    )
    assert queued[0]["trigger"] == "expiration"
    assert queued[0]["status"] == "ouverte"
    assert queued[0]["packet_hash"] == digest


def test_revised_definition_marks_dependent_method():
    system, document = _system()
    definition = system.knowledge.create_item(
        actor="investigation",
        canonical_key=DEFN,
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de variations relatives.",
    )
    method = system.knowledge.create_item(
        actor="investigation",
        canonical_key=METH,
        item_type="methode",
        nature="connaissance_reutilisable",
        title_fr="Méthode d'élasticité",
        title_en="Elasticity method",
        statement="Estimer sans publier de chiffre ici.",
        limits="Parcours F.",
    )
    _prove(system.knowledge, definition, document)
    _prove(system.knowledge, method, document)
    second = system.library.create_document(
        actor="source_adapter",
        source_id="openalex",
        title="Second note",
        language="en",
        published_on=date(2026, 2, 1),
        version_published_on=date(2026, 2, 1),
        license_class="libre",
        doc_type="article_revu",
    )
    _prove(system.knowledge, method, second)
    system.knowledge.add_relation(
        actor="investigation",
        from_item=METH,
        to_item=DEFN,
        relation="depends_on",
        note="dépendance de test",
    )
    _validate(system.knowledge, DEFN)
    _validate(system.knowledge, METH)
    system.knowledge.revise_item(
        DEFN,
        actor="investigation",
        statement="Rapport de variations relatives, ceteris paribus.",
        change_reason="Précision.",
        packet_hash=packet_digest(review_packet(system.knowledge, DEFN, actor="validation")),
    )
    assert system.knowledge.items[METH]["status"] == "under_review"


def test_source_health_degraded_is_journalized():
    system, _document = _system()
    record = report_source_health(
        system.library,
        actor="surveillance",
        source_id="crossref",
        health_status="degrade",
    )
    assert record["health_status"] == "degrade"
    assert any(event["action"] == "source.health" for event in system.governance.journal.events)


def test_stopped_task_raises_missing_heartbeat():
    system, _document = _system()
    system.watch.beat("source_health", items_processed=1, note="ok")
    system.governance.clock.advance(timedelta(days=2))
    alerts = system.watch.raise_missing_alerts()
    assert any(item["task"] == "source_health" for item in alerts)


def test_tampered_journal_raises_critical_alert():
    system, _document = _system()
    system.governance.journal.append(actor="orchestrator", action="probe", details={"n": "1"})
    try:
        system.governance.journal.update(1, details={"n": "2"})
    except AssetError as error:
        assert error.code == OUT_OF_DOMAIN
    else:
        raise AssertionError("journal modifié via update")
    system.governance.journal._events[-1]["details"] = {"n": "2"}
    try:
        system.watch.run_hash_chain_verify()
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
    else:
        raise AssertionError("journal altéré accepté")
    assert system.governance.incidents[0]["kind"] == "journal_broken"
    assert system.governance.writes_halted is True


def test_player_data_external_call_is_blocked():
    system, _document = _system()
    gateway = ModelGateway(
        aliases={
            "aliases": {
                "analysis": {
                    "status": "confirme",
                    "provider": "exemple",
                    "model_id": "exemple-non-appele",
                }
            }
        },
        governance=system.governance,
    )
    try:
        gateway.execute(
            GatewayRequest(
                task_id=new_object_id("task-", now=START),
                component="investigation",
                model_alias="analysis",
                inputs=(ObjectInput(DOC, "donnees_joueurs"),),
                output_schema={"type": "object"},
                skill_id="skill.plan_recherche",
                skill_version="1",
            )
        )
    except AssetError as error:
        assert error.code == OUT_OF_DOMAIN
    else:
        raise AssertionError("données joueurs envoyées")
    assert any(event["action"] == "external_call.blocked" for event in system.governance.journal.events)


def test_cost_cap_overrun_journals_refuse():
    system, _document = _system()
    task_id = new_object_id("task-", now=START)
    run_id = system.governance.start_run(
        actor="gateway",
        task_id=task_id,
        component="investigation",
        inputs=[DOC],
        skill_id="skill.plan_recherche",
        skill_version="1",
        model="exemple",
        model_version="0",
    )
    system.governance.finish_run(
        run_id,
        actor="gateway",
        status="succeeded",
        cost_usd="0.01",
    )
    assert system.governance.cost_alerts[0]["fallback"] == "refuse"
    assert any(event["action"] == "alert.cost.overrun" for event in system.governance.journal.events)
