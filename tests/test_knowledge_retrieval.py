from datetime import date, datetime, timezone

from asset_ia.akb.knowledge.interface import dispatch
from asset_ia.akb.knowledge.retrieve import get_item, search_items
from asset_ia.akb.knowledge.review import packet_digest, review_packet
from asset_ia.akb.knowledge.store import CHECKLIST_KEYS, CoreKnowledge
from asset_ia.akb.library.catalog import register_first_sources, register_institutional_sources
from asset_ia.akb.library.store import ResearchLibrary
from asset_ia.clock import Clock, iso_utc
from asset_ia.errors import AMBIGUOUS_INPUT, PRECONDITION_FAILED, AssetError
from asset_ia.governance import Governance
from asset_ia.ids import new_object_id
from asset_ia.messages import build_message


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


def _checklist():
    return {key: True for key in CHECKLIST_KEYS}


def _make(knowledge, document, **fields):
    payload = dict(
        actor="investigation",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_en="Untitled",
        statement="Énoncé.",
    )
    payload.update(fields)
    item = knowledge.create_item(**payload)
    knowledge.attach_evidence(
        item["canonical_key"],
        actor="investigation",
        evidence_kind="document",
        target_id=document["document_id"],
        target_version=document["current_version_id"],
        role="definition",
    )
    return item


def _validate(knowledge, item_id):
    knowledge.submit_review(item_id, actor="investigation")
    return knowledge.decide_review(
        item_id,
        actor="validation",
        decision="valider",
        checklist=_checklist(),
        packet_hash=packet_digest(review_packet(knowledge, item_id, actor="validation")),
    )


def test_a_read_fiche_shows_its_relations():
    knowledge, document = _world()
    definition = _make(
        knowledge,
        document,
        canonical_key="ck.demand.price_elasticity",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    method = _make(
        knowledge,
        document,
        canonical_key="ck.demand.elasticity_method",
        item_type="methode",
        title_fr="Méthode d'élasticité",
        title_en="Elasticity method",
        statement="Estimer l'élasticité-prix à partir de la définition.",
        limits="Ne calcule aucun chiffre ici.",
    )
    knowledge.add_relation(
        actor="investigation",
        from_item=method["canonical_key"],
        to_item=definition["canonical_key"],
        relation="uses",
        note="La méthode utilise la définition.",
    )
    read = get_item(knowledge, method["canonical_key"], actor="investigation")
    assert read["relations"] == [
        {
            "relation": "uses",
            "direction": "vers",
            "other": "ck.demand.price_elasticity",
            "resolved": False,
            "version": "v1.0",
            "status": "candidate",
            "linked_level": "leger",
            "linked_item_type": "definition",
            "linked_title_fr": "Élasticité-prix de la demande",
            "linked_title_en": "Price elasticity of demand",
            "linked_statement": "Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
            "linked_aliases": [
                {
                    "language": "en",
                    "alias": "Price elasticity of demand",
                    "kind": "traduction",
                },
                {
                    "language": "fr",
                    "alias": "Élasticité-prix de la demande",
                    "kind": "canonique",
                },
            ],
            "linked_created_at": "2026-11-17T21:00:00Z",
            "linked_source_gate": {"sources": ["crossref"], "kc06_ready": True},
            "note": "La méthode utilise la définition.",
        }
    ]
    other = get_item(knowledge, definition["canonical_key"], actor="investigation")
    assert other["relations"] == [
        {
            "relation": "uses",
            "direction": "depuis",
            "other": "ck.demand.elasticity_method",
            "version": "v1.0",
            "status": "candidate",
            "linked_level": "standard",
            "linked_item_type": "methode",
            "linked_title_fr": "Méthode d'élasticité",
            "linked_title_en": "Elasticity method",
            "linked_statement": "Estimer l'élasticité-prix à partir de la définition.",
            "linked_aliases": [
                {"language": "en", "alias": "Elasticity method", "kind": "traduction"},
                {"language": "fr", "alias": "Méthode d'élasticité", "kind": "canonique"},
            ],
            "linked_created_at": "2026-11-17T21:00:00Z",
            "linked_source_gate": {"sources": ["crossref"], "kc06_ready": False},
            "linked_limits": "Ne calcule aucun chiffre ici.",
            "note": "La méthode utilise la définition.",
        }
    ]
    assert read["status"] != "validated"
    proof = next(row for row in read["evidence"] if row["role"] == "definition")
    assert proof["source_id"] == "crossref"
    assert proof["authors"] == []
    assert proof["published_on"] == "2026-01-15"
    assert proof["tier"] == 2
    assert read["controls"] == []
    assert read["validation_level"] == "standard"
    assert read["proposer"] == "investigation"
    assert read["reviewer"] is None
    assert read["source_gate"] == {"sources": ["crossref"], "kc06_ready": False}
    assert other["source_gate"] == {"sources": ["crossref"], "kc06_ready": True}
    shown = packet_digest(review_packet(knowledge, read["canonical_key"], actor="validation"))
    assert get_item(knowledge, read["canonical_key"], actor="investigation")["packet_digest"] == shown


def test_t_kn_10_english_alias_returns_french_fiche():
    knowledge, document = _world()
    item = _make(
        knowledge,
        document,
        canonical_key="ck.demand.price_elasticity",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _validate(knowledge, item["canonical_key"])
    hits = search_items(knowledge, text="Price elasticity of demand", actor="investigation")
    assert len(hits["results"]) == 1
    card = hits["results"][0]
    assert card["canonical_key"] == "ck.demand.price_elasticity"
    assert card["title_fr"] == "Élasticité-prix de la demande"
    assert "quantity" not in card["statement"].lower()
    fetched = get_item(knowledge, "Price elasticity of demand", actor="investigation")
    assert fetched["canonical_key"] == "ck.demand.price_elasticity"
    assert fetched["statement"].startswith("Rapport de la variation")


def test_an_unmarked_translation_or_a_foreign_key_is_refused():
    knowledge, document = _world()
    item = _make(
        knowledge,
        document,
        canonical_key="ck.demand.price_elasticity",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    other = _make(
        knowledge,
        document,
        canonical_key="ck.demand.other_definition",
        title_fr="Autre définition",
        title_en="Other definition",
        statement="Énoncé distinct.",
    )
    try:
        knowledge.register_alias(
            item["canonical_key"],
            actor="investigation",
            language="en",
            alias="Price elasticity",
            kind="canonique",
        )
    except AssetError as error:
        assert error.code == AMBIGUOUS_INPUT
        assert "KC-16" in error.cause
    else:
        raise AssertionError("traduction enregistrée comme alias canonique")
    try:
        knowledge.register_alias(
            item["canonical_key"],
            actor="investigation",
            language="fr",
            alias=other["canonical_key"],
        )
    except AssetError as error:
        assert error.code == AMBIGUOUS_INPUT
        assert "KC-16" in error.cause
    else:
        raise AssertionError("alias aligné sur une autre clé")
    try:
        knowledge.register_alias(
            item["canonical_key"],
            actor="investigation",
            language="fr",
            alias="Autre libellé canonique",
            kind="canonique",
        )
    except AssetError as error:
        assert error.code == AMBIGUOUS_INPUT
        assert "KC-16" in error.cause
    else:
        raise AssertionError("second alias canonique accepté")
    assert knowledge.items[item["canonical_key"]]["aliases"]["en"] == [
        {"alias": "Price elasticity of demand", "kind": "traduction"}
    ]


def test_an_alias_is_refused_once_the_fiche_leaves_candidate():
    knowledge, document = _world()
    item = _make(
        knowledge,
        document,
        canonical_key="ck.demand.price_elasticity",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    before = [dict(row) for row in knowledge.items[item["canonical_key"]]["aliases"]["fr"]]
    try:
        knowledge.register_alias(
            item["canonical_key"],
            actor="investigation",
            language="fr",
            alias="libellé tardif",
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "hors candidate" in error.cause
    else:
        raise AssertionError("alias ajouté en revue")
    assert knowledge.items[item["canonical_key"]]["aliases"]["fr"] == before
    knowledge.decide_review(
        item["canonical_key"],
        actor="validation",
        decision="complements",
        checklist={key: False for key in CHECKLIST_KEYS},
        packet_hash=packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation")),
    )
    knowledge.register_alias(
        item["canonical_key"],
        actor="investigation",
        language="fr",
        alias="libellé rouvert",
    )
    labels = [row["alias"] for row in knowledge.items[item["canonical_key"]]["aliases"]["fr"]]
    assert "libellé rouvert" in labels
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    knowledge.decide_review(
        item["canonical_key"],
        actor="validation",
        decision="valider",
        checklist=_checklist(),
        packet_hash=packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation")),
    )
    try:
        knowledge.register_alias(
            item["canonical_key"],
            actor="investigation",
            language="fr",
            alias="libellé après validation",
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "hors candidate" in error.cause
    else:
        raise AssertionError("alias ajouté après validation")
    labels = [row["alias"] for row in knowledge.items[item["canonical_key"]]["aliases"]["fr"]]
    assert "libellé après validation" not in labels


def test_t_kn_11_homonym_taux_asks_for_precision():
    knowledge, document = _world()
    first = _make(
        knowledge,
        document,
        canonical_key="ck.rates.interest_rate",
        title_fr="Taux d'intérêt",
        title_en="Interest rate",
        statement="Prix de l'argent prêté.",
    )
    second = _make(
        knowledge,
        document,
        canonical_key="ck.rates.tax_rate",
        title_fr="Taux d'imposition",
        title_en="Tax rate",
        statement="Prélèvement proportionnel.",
    )
    knowledge.register_alias(
        first["canonical_key"], actor="investigation", language="fr", alias="taux"
    )
    knowledge.register_alias(
        second["canonical_key"], actor="investigation", language="fr", alias="taux"
    )
    _validate(knowledge, first["canonical_key"])
    _validate(knowledge, second["canonical_key"])
    try:
        search_items(knowledge, text="taux", actor="investigation")
    except AssetError as error:
        assert error.code == AMBIGUOUS_INPUT
        assert "précision" in error.cause.lower() or "homonym" in error.cause.lower()
        assert "ck.rates.interest_rate" in (error.alternative or "")
        assert "ck.rates.tax_rate" in (error.alternative or "")
    else:
        raise AssertionError("homonymie tranchée sans demande de précision")


def test_t_kn_12_default_search_hides_candidate_and_warns_contested():
    knowledge, document = _world()
    validated = _make(
        knowledge,
        document,
        canonical_key="ck.demand.price_elasticity",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Variation relative de la quantité au prix.",
    )
    candidate = _make(
        knowledge,
        document,
        canonical_key="ck.demand.income_elasticity",
        title_fr="Élasticité-revenu de la demande",
        title_en="Income elasticity of demand",
        statement="Variation relative de la quantité au revenu, liée au prix.",
    )
    contested = _make(
        knowledge,
        document,
        canonical_key="ck.demand.disputed_elasticity",
        title_fr="Élasticité contestée",
        title_en="Disputed elasticity",
        statement="Variation relative contestée au prix.",
    )
    _validate(knowledge, validated["canonical_key"])
    _validate(knowledge, contested["canonical_key"])
    knowledge.contest(
        contested["canonical_key"],
        actor="validation",
        reason="Source contradictoire datée.",
        packet_hash=packet_digest(
            review_packet(knowledge, contested["canonical_key"], actor="validation")
        ),
    )
    hits = search_items(knowledge, text="prix", actor="investigation")
    keys = [row["canonical_key"] for row in hits["results"]]
    assert "ck.demand.price_elasticity" in keys
    assert "ck.demand.income_elasticity" not in keys
    assert candidate["status"] == "candidate"
    assert "ck.demand.disputed_elasticity" in keys
    assert any("contested" in warning.lower() or "contest" in warning.lower() for warning in hits["warnings"])
    explicit = search_items(
        knowledge,
        text="prix",
        actor="investigation",
        statuses=["candidate"],
    )
    assert [row["canonical_key"] for row in explicit["results"]] == [
        "ck.demand.income_elasticity"
    ]
    assert any("non validée" in warning for warning in explicit["warnings"])
    from asset_ia.contracts import validate

    for row in hits["results"]:
        validate("knowledge_item_view.v1.json", row)


def test_vector_search_is_refused():
    knowledge, _document = _world()
    try:
        search_items(knowledge, text="prix", actor="investigation", mode="vector")
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "V-LB-02" in error.cause
    else:
        raise AssertionError("recherche vectorielle acceptée")


def test_knowledge_get_message_returns_status():
    knowledge, document = _world()
    item = _make(
        knowledge,
        document,
        canonical_key="ck.demand.price_elasticity",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _validate(knowledge, item["canonical_key"])
    now = knowledge.governance.clock.now()
    reply = dispatch(
        knowledge,
        build_message(
            message_type="knowledge.get",
            message_id=new_object_id("msg-", now=now),
            task_id="task-202611170001",
            sent_at=iso_utc(now),
            sender="orchestrator",
            payload={"key": "ck.demand.price_elasticity"},
        ),
    )
    assert reply["message_type"] == "knowledge.get.result"
    assert reply["payload"]["status"] == "validated"
    assert reply["payload"]["version_label"] == "v1.0"
    assert reply["payload"]["packet_digest"] == get_item(
        knowledge, item["canonical_key"], actor="investigation"
    )["packet_digest"]
    assert reply["payload"]["validation_level"]
    assert reply["payload"]["proposer"] == "investigation"
    from asset_ia.contracts import validate

    validate("knowledge_item_view.v1.json", reply["payload"])


def test_knowledge_get_marks_expired_parameter_at_as_of():
    knowledge, _document = _world()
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
    item = _make(
        knowledge,
        primary,
        canonical_key="ck.aqe.test_vintage",
        item_type="parametre_date",
        title_fr="Millésime de test",
        title_en="Test vintage",
        statement="Constante datée de test ; aucune valeur économique n'est publiée ici.",
        limits="Paramètre de test.",
        scope={"jurisdiction": "test"},
        expires_on="2026-11-16",
    )
    _validate(knowledge, item["canonical_key"])
    now = knowledge.governance.clock.now()
    reply = dispatch(
        knowledge,
        build_message(
            message_type="knowledge.get",
            message_id=new_object_id("msg-", now=now),
            task_id="task-202611170001",
            sent_at=iso_utc(now),
            sender="aqe",
            payload={"key": "ck.aqe.test_vintage", "as_of": "2026-11-16T00:00:00Z"},
        ),
    )
    assert "expirée à la date de référence" in reply["payload"]["warnings"]


def test_knowledge_search_message_lists_revalidation_alerts():
    from asset_ia.contracts import validate

    knowledge, document = _world()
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
    item = _make(
        knowledge,
        primary,
        canonical_key="ck.aqe.search_vintage",
        item_type="parametre_date",
        title_fr="Millésime recherche",
        title_en="Search vintage",
        statement="Constante datée visible à la recherche.",
        limits="Test.",
        scope={"jurisdiction": "test"},
        expires_on="2026-11-16",
    )
    _validate(knowledge, item["canonical_key"])
    digest = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    knowledge.scan_expiries(
        actor="surveillance",
        packet_hashes={item["canonical_key"]: digest},
    )
    now = knowledge.governance.clock.now()
    reply = dispatch(
        knowledge,
        build_message(
            message_type="knowledge.search",
            message_id=new_object_id("msg-", now=now),
            task_id="task-202611170001",
            sent_at=iso_utc(now),
            sender="orchestrator",
            payload={"text": "millésime recherche"},
        ),
    )
    assert reply["message_type"] == "knowledge.search.result"
    hit = next(
        row for row in reply["payload"]["results"] if row["canonical_key"] == item["canonical_key"]
    )
    assert hit["revalidation_alerts"] == [
        {
            "queue_id": hit["revalidation_alerts"][0]["queue_id"],
            "trigger": "expiration",
            "packet_hash": digest,
        }
    ]
    validate("knowledge_search_result.v1.json", reply["payload"])


def test_knowledge_get_message_lists_open_revalidation_alerts():
    from asset_ia.contracts import validate

    knowledge, document = _world()
    item = _make(
        knowledge,
        document,
        canonical_key="ck.demand.price_elasticity",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    digest = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    knowledge._mark_for_review(
        item["canonical_key"],
        actor="surveillance",
        trigger="method_version_changed",
        packet_hash=digest,
    )
    now = knowledge.governance.clock.now()
    reply = dispatch(
        knowledge,
        build_message(
            message_type="knowledge.get",
            message_id=new_object_id("msg-", now=now),
            task_id="task-202611170001",
            sent_at=iso_utc(now),
            sender="orchestrator",
            payload={"key": "ck.demand.price_elasticity"},
        ),
    )
    assert reply["message_type"] == "knowledge.get.result"
    assert reply["payload"]["revalidation_alerts"] == [
        {
            "queue_id": reply["payload"]["revalidation_alerts"][0]["queue_id"],
            "trigger": "method_version_changed",
            "packet_hash": digest,
        }
    ]
    validate("knowledge_item_view.v1.json", reply["payload"])


def test_get_item_lists_open_revalidation_alerts_with_trigger_and_hash():
    from asset_ia.contracts import validate

    knowledge, document = _world()
    item = _make(
        knowledge,
        document,
        canonical_key="ck.demand.price_elasticity",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    digest = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    knowledge._mark_for_review(
        item["canonical_key"],
        actor="surveillance",
        trigger="reference_test_failed",
        packet_hash=digest,
    )
    card = get_item(knowledge, item["canonical_key"], actor="investigation")
    assert "revalidation_alerts" in card
    assert card["revalidation_alerts"] == [
        {
            "queue_id": card["revalidation_alerts"][0]["queue_id"],
            "trigger": "reference_test_failed",
            "packet_hash": digest,
        }
    ]
    assert "alerte de revalidation ouverte" in card["warnings"]
    validate("knowledge_item_view.v1.json", card)
    other = _make(
        knowledge,
        document,
        canonical_key="ck.demand.other_elasticity",
        title_fr="Autre définition",
        title_en="Other definition",
        statement="Énoncé distinct.",
    )
    plain = get_item(knowledge, other["canonical_key"], actor="investigation")
    assert "revalidation_alerts" not in plain
    validate("knowledge_item_view.v1.json", plain)
