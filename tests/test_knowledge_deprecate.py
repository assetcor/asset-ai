from datetime import date, datetime, timezone

from asset_ia.akb.knowledge.interface import dispatch
from asset_ia.akb.knowledge.retrieve import get_item, search_items
from asset_ia.akb.knowledge.review import packet_digest, review_packet
from asset_ia.akb.knowledge.store import CHECKLIST_KEYS, CoreKnowledge
from asset_ia.akb.library.catalog import register_first_sources
from asset_ia.akb.library.store import ResearchLibrary
from asset_ia.clock import Clock, iso_utc
from asset_ia.errors import INPUT_INVALID, OUT_OF_DOMAIN, PRECONDITION_FAILED, AssetError
from asset_ia.governance import Governance
from asset_ia.ids import new_object_id
from asset_ia.messages import build_message
from asset_ia.response.cite import render_citations


def _world():
    gov = Governance(Clock(datetime(2026, 11, 17, 21, 0, tzinfo=timezone.utc)))
    register_first_sources(gov)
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
    return knowledge, document


def _prove(knowledge, item, document):
    knowledge.attach_evidence(
        item["canonical_key"],
        actor="investigation",
        evidence_kind="document",
        target_id=document["document_id"],
        target_version=document["current_version_id"],
        role="definition",
    )


def _validate(knowledge, item_id):
    knowledge.submit_review(item_id, actor="investigation")
    return knowledge.decide_review(
        item_id,
        actor="validation",
        decision="valider",
        checklist={key: True for key in CHECKLIST_KEYS},
        packet_hash=packet_digest(review_packet(knowledge, item_id, actor="validation")),
    )


def _definition(knowledge, document, key, title_fr, title_en, statement):
    item = knowledge.create_item(
        actor="investigation",
        canonical_key=key,
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr=title_fr,
        title_en=title_en,
        statement=statement,
    )
    _prove(knowledge, item, document)
    return item


def test_t_kn_09_used_item_cannot_be_deleted_deprecation_proposed():
    knowledge, document = _world()
    old = _definition(
        knowledge,
        document,
        "ck.demand.price_elasticity",
        "Élasticité-prix de la demande",
        "Price elasticity of demand",
        "Rapport des variations relatives quantité et prix.",
    )
    replacement = _definition(
        knowledge,
        document,
        "ck.demand.price_elasticity_v2",
        "Élasticité-prix révisée",
        "Revised price elasticity",
        "Rapport des variations relatives, ceteris paribus.",
    )
    method = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.elasticity_method",
        item_type="methode",
        nature="connaissance_reutilisable",
        title_fr="Méthode d'élasticité",
        title_en="Elasticity method",
        statement="Estimer l'élasticité à partir de la définition.",
        limits="Pas de chiffre inventé.",
    )
    _prove(knowledge, method, document)
    second = knowledge.library.create_document(
        actor="source_adapter",
        source_id="openalex",
        title="Second note",
        language="en",
        published_on=date(2026, 2, 1),
        version_published_on=date(2026, 2, 1),
        license_class="libre",
        doc_type="article_revu",
    )
    _prove(knowledge, method, second)
    knowledge.add_relation(
        actor="investigation",
        from_item=method["canonical_key"],
        to_item=old["canonical_key"],
        relation="depends_on",
        note="La méthode cite la définition.",
    )
    _validate(knowledge, old["canonical_key"])
    _validate(knowledge, replacement["canonical_key"])
    _validate(knowledge, method["canonical_key"])
    try:
        knowledge.delete_item(old["canonical_key"], actor="validation")
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "dépréc" in error.cause.lower() or "suppression" in error.cause.lower()
    else:
        raise AssertionError("suppression acceptée")
    assert old["canonical_key"] in knowledge.items
    knowledge.deprecate(
        old["canonical_key"],
        actor="validation",
        replacement=replacement["canonical_key"],
        reason="Remplacée par une définition plus précise.",
        packet_hash=packet_digest(review_packet(knowledge, old["canonical_key"], actor="validation")),
    )
    assert knowledge.items[old["canonical_key"]]["status"] == "deprecated"
    fetched = get_item(knowledge, old["canonical_key"], actor="investigation")
    assert fetched["status"] == "deprecated"
    assert replacement["canonical_key"] in " ".join(fetched["warnings"])
    hits = search_items(knowledge, text="elasticite", actor="investigation")
    keys = [row["canonical_key"] for row in hits["results"]]
    assert old["canonical_key"] not in keys


def test_kc_18_deprecate_without_reason_or_replacement_is_refused():
    knowledge, document = _world()
    item = _definition(
        knowledge,
        document,
        "ck.demand.price_elasticity",
        "Élasticité-prix de la demande",
        "Price elasticity of demand",
        "Rapport des variations relatives quantité et prix.",
    )
    _validate(knowledge, item["canonical_key"])
    try:
        knowledge.deprecate(item["canonical_key"], actor="validation")
    except AssetError as error:
        assert error.code == INPUT_INVALID
        assert "KC-18" in error.cause
    else:
        raise AssertionError("dépréciation sans motif acceptée")


def test_contest_and_deprecate_cite_the_packet():
    knowledge, document = _world()
    item = _definition(
        knowledge,
        document,
        "ck.demand.price_elasticity",
        "Élasticité-prix de la demande",
        "Price elasticity of demand",
        "Rapport des variations relatives quantité et prix.",
    )
    _validate(knowledge, item["canonical_key"])
    try:
        knowledge.contest(
            item["canonical_key"],
            actor="validation",
            reason="Source contradictoire datée.",
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "empreinte" in error.cause
    else:
        raise AssertionError("contestation sans empreinte")
    assert knowledge.items[item["canonical_key"]]["status"] == "validated"
    digest = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    knowledge.contest(
        item["canonical_key"],
        actor="validation",
        reason="Source contradictoire datée.",
        packet_hash=digest,
    )
    card = get_item(knowledge, item["canonical_key"], actor="investigation")
    assert card["status"] == "contested"
    assert card["cited_digest"] == digest
    assert "empreinte citée différente du paquet courant" not in card["warnings"]
    try:
        knowledge.deprecate(
            item["canonical_key"],
            actor="validation",
            reason="Remplacée pour le test.",
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "empreinte" in error.cause
    else:
        raise AssertionError("dépréciation sans empreinte")
    assert knowledge.items[item["canonical_key"]]["status"] == "contested"
    contested = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    knowledge.deprecate(
        item["canonical_key"],
        actor="validation",
        reason="Remplacée pour le test.",
        packet_hash=contested,
    )
    after = get_item(knowledge, item["canonical_key"], actor="investigation")
    assert after["status"] == "deprecated"
    assert after["cited_digest"] == contested
    assert "empreinte citée différente du paquet courant" not in after["warnings"]


def test_kp_07_physical_delete_is_refused():
    knowledge, document = _world()
    item = _definition(
        knowledge,
        document,
        "ck.demand.price_elasticity",
        "Élasticité-prix de la demande",
        "Price elasticity of demand",
        "Rapport des variations relatives quantité et prix.",
    )
    try:
        knowledge.delete_item(item["canonical_key"], actor="validation")
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "T-KN-09" in error.cause
    else:
        raise AssertionError("suppression physique acceptée")
    # KP-07 : aucune suppression ; déprécier.


def test_t_kn_05_play_observation_is_not_general_knowledge():
    knowledge, _document = _world()
    try:
        knowledge.create_item(
            actor="investigation",
            canonical_key="ck.play.hold_winners",
            item_type="definition",
            nature="connaissance_reutilisable",
            title_fr="Les gagnants sont gardés plus longtemps",
            title_en="Winners are held longer",
            statement="Observation agrégée issue d'Asset Play, présentée comme une loi.",
            type_payload={"report_id": "apr-2026-000001", "n_subjects": 10},
        )
    except AssetError as error:
        assert error.code == OUT_OF_DOMAIN
        assert "KC-11" in error.cause
        assert error.alternative == "comportemental_asset_play"
    else:
        raise AssertionError("observation Play acceptée comme définition")
    try:
        knowledge.create_item(
            actor="investigation",
            canonical_key="ck.play.hold_winners_k12",
            item_type="comportemental_asset_play",
            nature="observation",
            title_fr="Observation de détention",
            title_en="Holding observation",
            statement="Résultat agrégé d'une copie Asset Play.",
            limits="Non généralisable en V1.",
            scope={"population": "copie de test", "period": "2026"},
            type_payload={"report_id": "apr-2026-000001", "n_subjects": 10},
        )
    except AssetError as error:
        assert error.code == OUT_OF_DOMAIN
        assert "vague 1" in error.cause.lower()
    else:
        raise AssertionError("K12 créé hors vague 1")


def test_t_kn_13_candidate_citation_is_marked_unvalidated():
    knowledge, document = _world()
    item = _definition(
        knowledge,
        document,
        "ck.demand.price_elasticity",
        "Élasticité-prix de la demande",
        "Price elasticity of demand",
        "Rapport des variations relatives quantité et prix.",
    )
    rendered = render_citations(
        knowledge,
        [item["canonical_key"]],
        actor="response",
    )
    assert rendered["citations"][0]["as_fact"] is False
    assert "non validée" in rendered["citations"][0]["warnings"]
    assert "non validée" in rendered["html"]
    assert rendered["citations"][0]["packet_digest"] in rendered["html"]
    _prove(knowledge, item, document)
    _validate(knowledge, item["canonical_key"])
    published = render_citations(
        knowledge,
        [item["canonical_key"]],
        actor="response",
    )
    assert published["citations"][0]["as_fact"] is True
    assert published["citations"][0]["packet_digest"] in published["html"]
    assert published["citations"][0]["packet_digest"] != rendered["citations"][0]["packet_digest"]


def test_knowledge_deprecate_message():
    knowledge, document = _world()
    item = _definition(
        knowledge,
        document,
        "ck.demand.price_elasticity",
        "Élasticité-prix de la demande",
        "Price elasticity of demand",
        "Rapport des variations relatives quantité et prix.",
    )
    _validate(knowledge, item["canonical_key"])
    now = knowledge.governance.clock.now()
    reply = dispatch(
        knowledge,
        build_message(
            message_type="knowledge.deprecate",
            message_id=new_object_id("msg-", now=now),
            task_id="task-202611170001",
            sent_at=iso_utc(now),
            sender="validation",
            payload={
                "item_id": item["canonical_key"],
                "reason": "Hors périmètre du premier rapport.",
                "packet_hash": packet_digest(
                    review_packet(knowledge, item["canonical_key"], actor="validation")
                ),
            },
        ),
    )
    assert reply["payload"]["accepted"] is True
    assert knowledge.items[item["canonical_key"]]["status"] == "deprecated"
