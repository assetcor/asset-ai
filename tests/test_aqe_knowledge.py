from datetime import date, datetime, timezone

from asset_ia.aqe.engine import Engine
from asset_ia.contracts import validate
from asset_ia.akb.knowledge.review import packet_digest, review_packet
from asset_ia.akb.knowledge.store import CHECKLIST_KEYS, CoreKnowledge
from asset_ia.akb.library.catalog import register_first_sources, register_institutional_sources
from asset_ia.akb.library.store import ResearchLibrary
from asset_ia.clock import Clock
from asset_ia.errors import AMBIGUOUS_INPUT, OUT_OF_DOMAIN, PRECONDITION_FAILED, AssetError
from asset_ia.governance import Governance


def _gov():
    gov = Governance(Clock(datetime(2026, 11, 17, 21, 0, tzinfo=timezone.utc)))
    register_first_sources(gov)
    return gov


def _library(gov):
    library = ResearchLibrary(gov)
    document = library.create_document(
        actor="source_adapter",
        source_id="crossref",
        title="NPV manual",
        language="en",
        published_on=date(2026, 1, 15),
        version_published_on=date(2026, 1, 15),
        license_class="libre",
        doc_type="article_revu",
    )
    return library, document


def _inputs():
    return {
        "object_id": "doc-2026-000123",
        "version": "1",
        "as_of": "2026-11-16T00:00:00Z",
        "value": "1.25",
        "unit": "1",
    }


def _fiche(knowledge, document, **overrides):
    fields = dict(
        actor="investigation",
        canonical_key="ck.aqe.placeholder_identity",
        item_type="methode",
        nature="connaissance_reutilisable",
        title_fr="Identité de test",
        title_en="Test identity",
        statement="Renvoie l'entrée sans la transformer.",
        limits="Méthode de test, pas un calcul économique.",
        type_payload={"method_id": "aqe.placeholder.identity", "method_version": "0.1"},
    )
    fields.update(overrides)
    item = knowledge.create_item(**fields)
    knowledge.attach_evidence(
        item["canonical_key"],
        actor="investigation",
        evidence_kind="document",
        target_id=document["document_id"],
        target_version=document["current_version_id"],
        role="calcul",
    )
    return item


def test_compute_without_fiche_has_no_knowledge_ref():
    envelope = Engine().compute(
        method_id="aqe.placeholder.identity",
        task_id="task-0041",
        inputs=_inputs(),
    )
    assert "knowledge_ref" not in envelope
    assert envelope["result"]["value"] == "1.25"


def test_compute_with_knowledge_and_no_fiche_is_signaled():
    gov = _gov()
    library, _document = _library(gov)
    knowledge = CoreKnowledge(gov, library=library)
    envelope = Engine(gov, knowledge=knowledge).compute(
        method_id="aqe.placeholder.identity",
        task_id="task-0041",
        inputs=_inputs(),
    )
    assert "knowledge_ref" not in envelope
    assert any("sans fiche liée" in item for item in envelope["warnings"])


def test_compute_pins_candidate_fiche_and_marks_run():
    gov = _gov()
    library, document = _library(gov)
    knowledge = CoreKnowledge(gov, library=library)
    _fiche(knowledge, document)
    envelope = Engine(gov, knowledge=knowledge).compute(
        method_id="aqe.placeholder.identity",
        task_id="task-0041",
        inputs=_inputs(),
    )
    assert envelope["knowledge_ref"]["key"] == "ck.aqe.placeholder_identity"
    assert envelope["knowledge_ref"]["version"] == "v1.0"
    assert envelope["knowledge_ref"]["status_at_run"] == "candidate"
    assert any("non validated" in item or "non validée" in item for item in envelope["warnings"])
    assert envelope["result"]["value"] == "1.25"


def test_compute_pins_validated_fiche():
    gov = _gov()
    library, document = _library(gov)
    knowledge = CoreKnowledge(gov, library=library)
    item = _fiche(knowledge, document)
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    knowledge.decide_review(
        item["canonical_key"],
        actor="validation",
        decision="valider",
        checklist={key: True for key in CHECKLIST_KEYS},
        packet_hash=packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation")),
    )
    envelope = Engine(gov, knowledge=knowledge).compute(
        method_id="aqe.placeholder.identity",
        task_id="task-0041",
        inputs=_inputs(),
    )
    assert envelope["knowledge_ref"]["status_at_run"] == "validated"
    assert not any("non validée" in item for item in envelope["warnings"])


def test_compute_warns_when_a_revalidation_alert_is_open_on_a_validated_fiche():
    gov = _gov()
    library, document = _library(gov)
    knowledge = CoreKnowledge(gov, library=library)
    item = _fiche(knowledge, document)
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    knowledge.decide_review(
        item["canonical_key"],
        actor="validation",
        decision="valider",
        checklist={key: True for key in CHECKLIST_KEYS},
        packet_hash=packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation")),
    )
    digest = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    knowledge._enqueue(
        item["canonical_key"],
        "source_updated",
        actor="surveillance",
        packet_hash=digest,
    )
    envelope = Engine(gov, knowledge=knowledge).compute(
        method_id="aqe.placeholder.identity",
        task_id="task-0041",
        inputs=_inputs(),
    )
    assert envelope["knowledge_ref"]["status_at_run"] == "validated"
    assert "alerte de revalidation ouverte" in envelope["warnings"]
    assert envelope["knowledge_ref"]["revalidation_alerts"] == [
        {
            "queue_id": envelope["knowledge_ref"]["revalidation_alerts"][0]["queue_id"],
            "trigger": "source_updated",
            "packet_hash": digest,
        }
    ]
    validate("result_envelope.v1.json", envelope)


def test_compute_envelope_omits_revalidation_alerts_when_queue_is_empty():
    gov = _gov()
    library, document = _library(gov)
    knowledge = CoreKnowledge(gov, library=library)
    item = _fiche(knowledge, document)
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    knowledge.decide_review(
        item["canonical_key"],
        actor="validation",
        decision="valider",
        checklist={key: True for key in CHECKLIST_KEYS},
        packet_hash=packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation")),
    )
    envelope = Engine(gov, knowledge=knowledge).compute(
        method_id="aqe.placeholder.identity",
        task_id="task-0041",
        inputs=_inputs(),
    )
    assert envelope["knowledge_ref"]["status_at_run"] == "validated"
    assert "revalidation_alerts" not in envelope["knowledge_ref"]
    validate("result_envelope.v1.json", envelope)


def test_revised_fiche_warns_on_compute():
    gov = _gov()
    library, document = _library(gov)
    knowledge = CoreKnowledge(gov, library=library)
    item = _fiche(knowledge, document)
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    knowledge.decide_review(
        item["canonical_key"],
        actor="validation",
        decision="valider",
        checklist={key: True for key in CHECKLIST_KEYS},
        packet_hash=packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation")),
    )
    knowledge.revise_item(
        item["canonical_key"],
        actor="investigation",
        statement="Renvoie l'entrée ; révision de libellé.",
        change_reason="Précision.",
        packet_hash=packet_digest(
            review_packet(knowledge, item["canonical_key"], actor="validation")
        ),
    )
    envelope = Engine(gov, knowledge=knowledge).compute(
        method_id="aqe.placeholder.identity",
        task_id="task-0041",
        inputs=_inputs(),
    )
    assert envelope["knowledge_ref"]["status_at_run"] == "under_review"
    assert envelope["knowledge_ref"]["version"] == "v2.0"
    assert any("revalidation" in item for item in envelope["warnings"])


def test_two_fiches_for_one_method_are_ambiguous():
    gov = _gov()
    library, document = _library(gov)
    knowledge = CoreKnowledge(gov, library=library)
    _fiche(knowledge, document)
    _fiche(
        knowledge,
        document,
        canonical_key="ck.aqe.placeholder_identity_dup",
        title_fr="Identité dupliquée",
        title_en="Duplicate identity",
    )
    try:
        Engine(gov, knowledge=knowledge).compute(
            method_id="aqe.placeholder.identity",
            task_id="task-0041",
            inputs=_inputs(),
        )
    except AssetError as error:
        assert error.code == AMBIGUOUS_INPUT
    else:
        raise AssertionError("deux fiches pour une méthode acceptées")


def test_an_unvalidated_critical_parameter_blocks_method_validation():
    gov = _gov()
    library, document = _library(gov)
    knowledge = CoreKnowledge(gov, library=library)
    method = _fiche(knowledge, document)
    param = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.aqe.test_vintage",
        item_type="parametre_date",
        nature="connaissance_reutilisable",
        title_fr="Millésime de test",
        title_en="Test vintage",
        statement="Constante datée de test ; aucune valeur économique n'est publiée ici.",
        limits="Paramètre de test.",
        scope={"jurisdiction": "test"},
        expires_on="2026-12-31",
    )
    knowledge.attach_evidence(
        param["canonical_key"],
        actor="investigation",
        evidence_kind="document",
        target_id=document["document_id"],
        target_version=document["current_version_id"],
        role="calcul",
    )
    knowledge.add_relation(
        actor="investigation",
        from_item=method["canonical_key"],
        to_item=param["canonical_key"],
        relation="depends_on",
        note="La méthode dépend du paramètre daté.",
    )
    knowledge.submit_review(method["canonical_key"], actor="investigation")
    try:
        knowledge.decide_review(
            method["canonical_key"],
            actor="validation",
            decision="valider",
            checklist={key: True for key in CHECKLIST_KEYS},
            packet_hash=packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation")),
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "dépendance non résolue" in error.cause
    else:
        raise AssertionError("méthode validée malgré un paramètre non validé")
    assert knowledge.items[method["canonical_key"]]["status"] == "under_review"
    assert knowledge.items[param["canonical_key"]]["status"] == "candidate"


def _validated_method_with_param(knowledge, document, *, expires_on, contest=False):
    method = _fiche(knowledge, document)
    param = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.aqe.test_vintage",
        item_type="parametre_date",
        nature="connaissance_reutilisable",
        title_fr="Millésime de test",
        title_en="Test vintage",
        statement="Constante datée de test ; aucune valeur économique n'est publiée ici.",
        limits="Paramètre de test.",
        scope={"jurisdiction": "test"},
        expires_on=expires_on,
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
    knowledge.attach_evidence(
        param["canonical_key"],
        actor="investigation",
        evidence_kind="document",
        target_id=primary["document_id"],
        target_version=primary["current_version_id"],
        role="calcul",
    )
    knowledge.add_relation(
        actor="investigation",
        from_item=method["canonical_key"],
        to_item=param["canonical_key"],
        relation="depends_on",
        note="La méthode dépend du paramètre daté.",
    )
    for key in (param["canonical_key"], method["canonical_key"]):
        knowledge.submit_review(key, actor="investigation")
        knowledge.decide_review(
            key,
            actor="validation",
            decision="valider",
            checklist={item: True for item in CHECKLIST_KEYS},
            packet_hash=packet_digest(review_packet(knowledge, key, actor="validation")),
        )
    if contest:
        knowledge.contest(
            param["canonical_key"],
            actor="validation",
            reason="Source contradictoire datée.",
            packet_hash=packet_digest(
                review_packet(knowledge, param["canonical_key"], actor="validation")
            ),
        )
    return param


def test_expired_critical_parameter_is_out_of_domain():
    gov = _gov()
    library, document = _library(gov)
    knowledge = CoreKnowledge(gov, library=library)
    _validated_method_with_param(knowledge, document, expires_on="2026-11-16")
    envelope = Engine(gov, knowledge=knowledge).compute(
        method_id="aqe.placeholder.identity",
        task_id="task-0041",
        inputs=_inputs(),
    )
    assert envelope["error"]["code"] == OUT_OF_DOMAIN
    assert "expiré" in envelope["error"]["cause"]
    used = envelope["parameters_used"][0]
    assert used["ck_key"] == "ck.aqe.test_vintage"
    assert used["expires_on"] == "2026-11-16"
    assert used["as_of"] == "2026-11-16"


def test_contested_critical_parameter_is_out_of_domain():
    gov = _gov()
    library, document = _library(gov)
    knowledge = CoreKnowledge(gov, library=library)
    _validated_method_with_param(
        knowledge, document, expires_on="2026-12-31", contest=True
    )
    envelope = Engine(gov, knowledge=knowledge).compute(
        method_id="aqe.placeholder.identity",
        task_id="task-0041",
        inputs=_inputs(),
    )
    assert envelope["error"]["code"] == OUT_OF_DOMAIN
    assert "contesté" in envelope["error"]["cause"]


def test_current_critical_parameter_is_pinned():
    gov = _gov()
    library, document = _library(gov)
    knowledge = CoreKnowledge(gov, library=library)
    _validated_method_with_param(knowledge, document, expires_on="2026-12-31")
    envelope = Engine(gov, knowledge=knowledge).compute(
        method_id="aqe.placeholder.identity",
        task_id="task-0041",
        inputs=_inputs(),
    )
    assert envelope["result"]["value"] == "1.25"
    assert envelope["parameters_used"][0]["version"] == "v1.0"
