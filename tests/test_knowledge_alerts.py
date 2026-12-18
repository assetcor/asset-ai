from datetime import date, datetime, timezone

from asset_ia.akb.knowledge.retrieve import get_item
from asset_ia.akb.knowledge.review import packet_digest, review_packet
from asset_ia.akb.knowledge.store import CHECKLIST_KEYS, CoreKnowledge
from asset_ia.akb.library.catalog import register_first_sources
from asset_ia.akb.library.relations import propose_relation
from asset_ia.akb.library.store import ResearchLibrary
from asset_ia.clock import Clock
from asset_ia.governance import Governance


def _world():
    gov = Governance(Clock(datetime(2026, 11, 17, 21, 0, tzinfo=timezone.utc)))
    register_first_sources(gov)
    library = ResearchLibrary(gov)
    knowledge = CoreKnowledge(gov, library=library)
    first = library.create_document(
        actor="source_adapter",
        source_id="crossref",
        title="Manual of demand",
        language="en",
        published_on=date(2026, 1, 15),
        version_published_on=date(2026, 1, 15),
        license_class="libre",
        doc_type="article_revu",
    )
    second = library.create_document(
        actor="source_adapter",
        source_id="crossref",
        title="Contrary demand note",
        language="en",
        published_on=date(2026, 2, 1),
        version_published_on=date(2026, 2, 1),
        license_class="libre",
        doc_type="article_revu",
    )
    return knowledge, library, first, second


def _passage(library, document, text):
    return library.add_passage(
        document["current_version_id"],
        actor="source_adapter",
        text=text,
        section_path="1",
        position=1,
    )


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
    return knowledge.decide_review(
        item_id,
        actor="validation",
        decision="valider",
        checklist={key: True for key in CHECKLIST_KEYS},
        packet_hash=packet_digest(review_packet(knowledge, item_id, actor="validation")),
    )


def test_t_kn_15_library_contradiction_contests_fiche():
    knowledge, library, first, second = _world()
    passage = _passage(library, first, "effet des taux directeurs")
    _passage(library, second, "effet des taux directeurs")
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport des variations relatives quantité et prix.",
    )
    _prove(knowledge, item, first)
    _validate(knowledge, item["canonical_key"])
    relation = propose_relation(
        library,
        actor="investigation",
        from_id=first["document_id"],
        to_id=second["document_id"],
        relation="contradicts",
        note="resultats opposes sur un perimetre comparable",
        passages=[{"passage_id": passage["passage_id"], "quote": "effet des taux directeurs"}],
        question="effet des taux directeurs",
        causes={
            "periode": "meme periode",
            "donnees": "echantillons distincts",
            "definitions": "",
            "methode": "specifications distinctes",
            "population": "",
        },
    )
    digest = packet_digest(
        review_packet(knowledge, item["canonical_key"], actor="validation")
    )
    flagged = knowledge.flag_contradiction(
        actor="surveillance",
        relation_id=relation["relation_id"],
        packet_hashes={item["canonical_key"]: digest},
    )
    assert flagged[0]["canonical_key"] == "ck.demand.price_elasticity"
    assert knowledge.items[item["canonical_key"]]["status"] == "contested"
    card = get_item(knowledge, item["canonical_key"], actor="investigation")
    assert card["status"] == "contested"
    assert card["divergences"]
    assert card["divergences"][0]["divergence_id"] == relation["divergence_id"]


def test_a_contradiction_without_the_packet_hash_is_refused():
    from asset_ia.errors import PRECONDITION_FAILED, AssetError

    knowledge, library, first, second = _world()
    passage = _passage(library, first, "effet des taux directeurs")
    _passage(library, second, "effet des taux directeurs")
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _prove(knowledge, item, first)
    _validate(knowledge, item["canonical_key"])
    relation = propose_relation(
        library,
        actor="investigation",
        from_id=first["document_id"],
        to_id=second["document_id"],
        relation="contradicts",
        note="Une étude ne trouve pas d'effet, l'autre en trouve un.",
        question="effet des taux directeurs",
        passages=[{"passage_id": passage["passage_id"], "quote": "effet des taux directeurs"}],
        causes={
            "periode": "meme periode",
            "donnees": "echantillons distincts",
            "definitions": "",
            "methode": "specifications distinctes",
            "population": "",
        },
    )
    try:
        knowledge.flag_contradiction(
            actor="surveillance",
            relation_id=relation["relation_id"],
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "empreinte" in error.cause
    else:
        raise AssertionError("contradiction sans empreinte acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "validated"
    digest = packet_digest(
        review_packet(knowledge, item["canonical_key"], actor="validation")
    )
    try:
        knowledge.flag_contradiction(
            actor="surveillance",
            relation_id=relation["relation_id"],
            packet_hashes={item["canonical_key"]: "0" * 64},
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("contradiction avec empreinte périmée acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "validated"
    flagged = knowledge.flag_contradiction(
        actor="surveillance",
        relation_id=relation["relation_id"],
        packet_hashes={item["canonical_key"]: digest},
    )
    assert flagged[0]["canonical_key"] == item["canonical_key"]
    assert knowledge.items[item["canonical_key"]]["status"] == "contested"


def test_t_kn_16_new_source_version_alerts_without_silent_status_change():
    knowledge, library, first, _second = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport des variations relatives quantité et prix.",
    )
    _prove(knowledge, item, first)
    _validate(knowledge, item["canonical_key"])
    library.add_document_version(
        first["document_id"],
        actor="source_adapter",
        version_label="v2",
        published_on=date(2026, 6, 1),
    )
    digest = packet_digest(
        review_packet(knowledge, item["canonical_key"], actor="validation")
    )
    queued = knowledge.flag_source_update(
        actor="surveillance",
        document_id=first["document_id"],
        packet_hashes={item["canonical_key"]: digest},
    )
    assert queued[0]["trigger"] == "source_updated"
    assert knowledge.items[item["canonical_key"]]["status"] == "validated"
    card = get_item(knowledge, item["canonical_key"], actor="investigation")
    assert any("version" in warning.lower() or "source" in warning.lower() for warning in card["warnings"])


def test_a_source_update_without_the_packet_hash_is_refused():
    from asset_ia.errors import PRECONDITION_FAILED, AssetError

    knowledge, library, first, _second = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport des variations relatives quantité et prix.",
    )
    _prove(knowledge, item, first)
    _validate(knowledge, item["canonical_key"])
    library.add_document_version(
        first["document_id"],
        actor="source_adapter",
        version_label="v2",
        published_on=date(2026, 6, 1),
    )
    try:
        knowledge.flag_source_update(
            actor="surveillance",
            document_id=first["document_id"],
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "empreinte" in error.cause
    else:
        raise AssertionError("mise à jour de source sans empreinte acceptée")
    assert knowledge.items[item["canonical_key"]].get("source_updated") in (None, {})
    digest = packet_digest(
        review_packet(knowledge, item["canonical_key"], actor="validation")
    )
    try:
        knowledge.flag_source_update(
            actor="surveillance",
            document_id=first["document_id"],
            packet_hashes={item["canonical_key"]: "0" * 64},
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("mise à jour de source avec empreinte périmée acceptée")
    assert knowledge.items[item["canonical_key"]].get("source_updated") in (None, {})
    queued = knowledge.flag_source_update(
        actor="surveillance",
        document_id=first["document_id"],
        packet_hashes={item["canonical_key"]: digest},
    )
    assert queued[0]["trigger"] == "source_updated"
    assert knowledge.items[item["canonical_key"]]["status"] == "validated"
    assert knowledge.items[item["canonical_key"]]["source_updated"]["current_version"] == (
        library.documents[first["document_id"]]["current_version_id"]
    )
