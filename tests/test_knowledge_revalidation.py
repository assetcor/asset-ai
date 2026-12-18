from datetime import date, datetime, timezone

from asset_ia.akb.knowledge.interface import dispatch
from asset_ia.akb.knowledge.retrieve import get_item
from asset_ia.akb.knowledge.review import packet_digest, review_packet
from asset_ia.akb.knowledge.vocab import REVALIDATION_QUEUE_CLOSED, REVALIDATION_QUEUE_OPEN
from asset_ia.akb.knowledge.store import CHECKLIST_KEYS, CoreKnowledge
from asset_ia.akb.library.catalog import register_first_sources, register_institutional_sources
from asset_ia.akb.library.store import ResearchLibrary
from asset_ia.akb.library.surveillance import apply_retraction_alert
from asset_ia.clock import Clock, iso_utc
from asset_ia.errors import PRECONDITION_FAILED, AssetError
from asset_ia.governance import Governance
from asset_ia.ids import new_object_id
from asset_ia.contracts import validate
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
    return knowledge, library, document


def _eurostat(library):
    register_institutional_sources(library.governance)
    return library.create_document(
        actor="source_adapter",
        source_id="eurostat",
        title="Eurostat release",
        language="en",
        published_on=date(2026, 1, 15),
        version_published_on=date(2026, 1, 15),
        license_class="libre",
        doc_type="article_revu",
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


def test_t_kn_06_expired_dated_constant_enters_revalidation_queue():
    knowledge, _library, document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.policy.test_vintage",
        item_type="parametre_date",
        nature="connaissance_reutilisable",
        title_fr="Millésime de test",
        title_en="Test vintage",
        statement="Constante datée de test ; aucune valeur économique n'est publiée ici.",
        limits="Uniquement pour T-KN-06.",
        scope={"jurisdiction": "test"},
        expires_on="2026-11-16",
    )
    _prove(knowledge, item, _eurostat(_library))
    _validate(knowledge, item["canonical_key"])
    digest = packet_digest(
        review_packet(knowledge, item["canonical_key"], actor="validation")
    )
    hashes = {item["canonical_key"]: digest}
    queued = knowledge.scan_expiries(actor="surveillance", packet_hashes=hashes)
    assert len(queued) == 1
    assert queued[0]["item_id"] == "ck.policy.test_vintage"
    assert queued[0]["trigger"] == "expiration"
    assert queued[0]["status"] == "ouverte"
    assert queued[0]["packet_hash"] == digest
    assert knowledge.items[item["canonical_key"]]["status"] == "validated"
    again = knowledge.scan_expiries(actor="surveillance", packet_hashes=hashes)
    assert len(again) == 1


def test_an_expiration_without_the_packet_hash_is_refused():
    knowledge, _library, document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.policy.test_vintage",
        item_type="parametre_date",
        nature="connaissance_reutilisable",
        title_fr="Millésime de test",
        title_en="Test vintage",
        statement="Constante datée de test ; aucune valeur économique n'est publiée ici.",
        limits="Uniquement pour l'empreinte d'expiration.",
        scope={"jurisdiction": "test"},
        expires_on="2026-11-16",
    )
    _prove(knowledge, item, _eurostat(_library))
    _validate(knowledge, item["canonical_key"])
    try:
        knowledge.scan_expiries(actor="surveillance")
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "empreinte" in error.cause
    else:
        raise AssertionError("expiration sans empreinte acceptée")
    assert knowledge.queue == {}
    assert knowledge.items[item["canonical_key"]]["status"] == "validated"
    digest = packet_digest(
        review_packet(knowledge, item["canonical_key"], actor="validation")
    )
    try:
        knowledge.scan_expiries(
            actor="surveillance",
            packet_hashes={item["canonical_key"]: "0" * 64},
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("expiration avec empreinte périmée acceptée")
    assert knowledge.queue == {}
    assert knowledge.items[item["canonical_key"]]["status"] == "validated"
    now = knowledge.governance.clock.now()
    reply = dispatch(
        knowledge,
        build_message(
            message_type="knowledge.revalidation.alert",
            message_id=new_object_id("msg-", now=now),
            task_id="task-202611170003",
            sent_at=iso_utc(now),
            sender="surveillance",
            payload={
                "trigger": "expiration",
                "packet_hashes": {item["canonical_key"]: digest},
            },
        ),
    )
    assert reply["payload"]["accepted"] is True
    assert knowledge.items[item["canonical_key"]]["status"] == "validated"
    assert any(
        row["trigger"] == "expiration" and row.get("packet_hash") == digest
        for row in knowledge.queue.values()
    )


def test_t_kn_07_retracted_source_sends_fiche_under_review():
    knowledge, library, document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _prove(knowledge, item, document)
    _validate(knowledge, item["canonical_key"])
    apply_retraction_alert(
        library,
        actor="surveillance",
        document_id=document["document_id"],
        update_kind="retractation",
        alert_source="crossref",
    )
    digest = packet_digest(
        review_packet(knowledge, item["canonical_key"], actor="validation")
    )
    flagged = knowledge.flag_retraction(
        actor="surveillance",
        document_id=document["document_id"],
        packet_hashes={item["canonical_key"]: digest},
    )
    assert flagged[0]["item_id"] == "ck.demand.price_elasticity"
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"
    assert any(row["trigger"] == "retraction" for row in knowledge.queue.values())


def test_a_retraction_without_the_packet_hash_is_refused():
    knowledge, library, document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _prove(knowledge, item, document)
    _validate(knowledge, item["canonical_key"])
    apply_retraction_alert(
        library,
        actor="surveillance",
        document_id=document["document_id"],
        update_kind="retractation",
        alert_source="crossref",
    )
    try:
        knowledge.flag_retraction(
            actor="surveillance",
            document_id=document["document_id"],
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "empreinte" in error.cause
    else:
        raise AssertionError("rétractation sans empreinte acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "validated"
    digest = packet_digest(
        review_packet(knowledge, item["canonical_key"], actor="validation")
    )
    try:
        knowledge.flag_retraction(
            actor="surveillance",
            document_id=document["document_id"],
            packet_hashes={item["canonical_key"]: "0" * 64},
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("rétractation avec empreinte périmée acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "validated"
    flagged = knowledge.flag_retraction(
        actor="surveillance",
        document_id=document["document_id"],
        packet_hashes={item["canonical_key"]: digest},
    )
    assert flagged[0]["item_id"] == item["canonical_key"]
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"


def test_t_kn_08_revised_definition_marks_dependent_method():
    knowledge, _library, document = _world()
    definition = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    method = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.elasticity_method",
        item_type="methode",
        nature="connaissance_reutilisable",
        title_fr="Méthode d'élasticité",
        title_en="Elasticity method",
        statement="Estimer l'élasticité-prix à partir de la définition.",
        limits="Ne calcule aucun chiffre ici.",
    )
    _prove(knowledge, definition, document)
    _prove(knowledge, method, document)
    second = _library.create_document(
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
        to_item=definition["canonical_key"],
        relation="depends_on",
        note="La méthode s'appuie sur la définition.",
    )
    _validate(knowledge, definition["canonical_key"])
    _validate(knowledge, method["canonical_key"])
    previous = knowledge.items[definition["canonical_key"]]["current_version_id"]
    digest = packet_digest(
        review_packet(knowledge, definition["canonical_key"], actor="validation")
    )
    knowledge.revise_item(
        definition["canonical_key"],
        actor="investigation",
        statement="Rapport de variations relatives, ceteris paribus, dans un marché défini.",
        change_reason="Précision de portée.",
        packet_hash=digest,
    )
    current = knowledge.items[definition["canonical_key"]]["current_version_id"]
    previous_targets = {
        row["target_id"] for row in knowledge.evidence.values() if row["version_id"] == previous
    }
    current_targets = {
        row["target_id"] for row in knowledge.evidence.values() if row["version_id"] == current
    }
    assert previous != current
    assert previous_targets == {document["document_id"]}
    assert current_targets == {document["document_id"]}
    assert knowledge.versions[current]["impact"] == [method["canonical_key"]]
    assert knowledge.items[definition["canonical_key"]]["status"] == "under_review"
    del knowledge.versions[current]["impact"]
    try:
        knowledge.decide_review(
            definition["canonical_key"],
            actor="validation",
            decision="valider",
            checklist={key: True for key in CHECKLIST_KEYS},
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
    else:
        raise AssertionError("validation sans analyse d'impact")
    assert knowledge.items[definition["canonical_key"]]["status"] == "under_review"
    knowledge.versions[current]["impact"] = [method["canonical_key"]]
    try:
        knowledge.decide_review(
            method["canonical_key"],
            actor="validation",
            decision="valider",
            checklist={key: True for key in CHECKLIST_KEYS},
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "dépendance" in error.cause
    else:
        raise AssertionError("méthode validée malgré une dépendance en revue")
    assert knowledge.items[method["canonical_key"]]["status"] == "under_review"
    other = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.elasticity_method_bis",
        item_type="methode",
        nature="connaissance_reutilisable",
        title_fr="Autre méthode d'élasticité",
        title_en="Other elasticity method",
        statement="Estimer l'élasticité à partir de la même définition.",
        limits="Ne calcule aucun chiffre ici.",
    )
    knowledge.add_relation(
        actor="investigation",
        from_item=other["canonical_key"],
        to_item=definition["canonical_key"],
        relation="uses",
        note="Seconde méthode, même définition.",
    )
    assert knowledge.versions[current]["impact"] == [
        method["canonical_key"],
        other["canonical_key"],
    ]
    assert any(
        row["item_id"] == other["canonical_key"] and row["trigger"] == "dependency_changed"
        for row in knowledge.queue.values()
    )
    knowledge.versions[current]["impact"] = [method["canonical_key"]]
    try:
        knowledge.decide_review(
            definition["canonical_key"],
            actor="validation",
            decision="valider",
            checklist={key: True for key in CHECKLIST_KEYS},
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmée" in error.cause
    else:
        raise AssertionError("validation avec une analyse d'impact périmée")
    assert knowledge.items[definition["canonical_key"]]["status"] == "under_review"
    assert any(
        row["item_id"] == method["canonical_key"] and row["trigger"] == "dependency_changed"
        for row in knowledge.queue.values()
    )


def test_circular_relation_is_refused():
    knowledge, _library, document = _world()
    first = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix",
        title_en="Price elasticity",
        statement="Première définition.",
    )
    second = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.income_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-revenu",
        title_en="Income elasticity",
        statement="Seconde définition.",
    )
    _prove(knowledge, first, document)
    _prove(knowledge, second, document)
    knowledge.add_relation(
        actor="investigation",
        from_item=first["canonical_key"],
        to_item=second["canonical_key"],
        relation="depends_on",
        note="Lien de test.",
    )
    try:
        knowledge.add_relation(
            actor="investigation",
            from_item=second["canonical_key"],
            to_item=first["canonical_key"],
            relation="depends_on",
            note="Cycle.",
        )
    except Exception as error:
        assert "KC-13" in str(error)
    else:
        raise AssertionError("cycle accepté")


def test_revising_a_validated_fiche_requires_the_packet_hash():
    knowledge, _library, document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _prove(knowledge, item, document)
    _validate(knowledge, item["canonical_key"])
    previous = knowledge.items[item["canonical_key"]]["current_version_id"]
    try:
        knowledge.revise_item(
            item["canonical_key"],
            actor="investigation",
            statement="Rapport de variations relatives, ceteris paribus, dans un marché défini.",
            change_reason="Précision de portée.",
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "empreinte" in error.cause
    else:
        raise AssertionError("révision sans empreinte acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "validated"
    assert knowledge.items[item["canonical_key"]]["current_version_id"] == previous
    digest = packet_digest(
        review_packet(knowledge, item["canonical_key"], actor="validation")
    )
    try:
        knowledge.revise_item(
            item["canonical_key"],
            actor="investigation",
            statement="Rapport de variations relatives, ceteris paribus, dans un marché défini.",
            change_reason="Précision de portée.",
            packet_hash="0" * 64,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("révision avec empreinte périmée acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "validated"
    assert knowledge.items[item["canonical_key"]]["current_version_id"] == previous
    knowledge.revise_item(
        item["canonical_key"],
        actor="investigation",
        statement="Rapport de variations relatives, ceteris paribus, dans un marché défini.",
        change_reason="Précision de portée.",
        packet_hash=digest,
    )
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"
    assert knowledge.items[item["canonical_key"]]["current_version_id"] != previous
    assert any(
        event["action"] == "knowledge.item.revise"
        and event["details"].get("packet_hash") == digest
        for event in knowledge.governance.journal.events
    )


def test_marking_a_validated_fiche_for_review_requires_the_packet_hash():
    knowledge, _library, document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _prove(knowledge, item, document)
    _validate(knowledge, item["canonical_key"])
    try:
        knowledge._mark_for_review(
            item["canonical_key"],
            actor="surveillance",
            trigger="reference_test_failed",
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "empreinte" in error.cause
    else:
        raise AssertionError("remise en revue sans empreinte acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "validated"
    digest = packet_digest(
        review_packet(knowledge, item["canonical_key"], actor="validation")
    )
    try:
        knowledge._mark_for_review(
            item["canonical_key"],
            actor="surveillance",
            trigger="reference_test_failed",
            packet_hash="0" * 64,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("remise en revue avec empreinte périmée acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "validated"
    now = knowledge.governance.clock.now()
    reply = dispatch(
        knowledge,
        build_message(
            message_type="knowledge.revalidation.alert",
            message_id=new_object_id("msg-", now=now),
            task_id="task-202611170002",
            sent_at=iso_utc(now),
            sender="surveillance",
            payload={
                "trigger": "reference_test_failed",
                "item_id": item["canonical_key"],
                "packet_hashes": {item["canonical_key"]: digest},
            },
        ),
    )
    assert reply["payload"]["accepted"] is True
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"
    after = packet_digest(
        review_packet(knowledge, item["canonical_key"], actor="validation")
    )
    assert after != digest
    assert any(
        row["trigger"] == "reference_test_failed" and row.get("packet_hash") == after
        for row in knowledge.queue.values()
    )


def test_an_open_revalidation_entry_refreshes_its_packet_hash_when_the_packet_changes():
    knowledge, _library, document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _prove(knowledge, item, document)
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    first = packet_digest(
        review_packet(knowledge, item["canonical_key"], actor="validation")
    )
    knowledge._mark_for_review(
        item["canonical_key"],
        actor="surveillance",
        trigger="reference_test_failed",
        packet_hash=first,
    )
    knowledge.items[item["canonical_key"]]["review_note"] = "Suivi sans chiffre."
    second = packet_digest(
        review_packet(knowledge, item["canonical_key"], actor="validation")
    )
    assert second != first
    refreshed = knowledge._mark_for_review(
        item["canonical_key"],
        actor="surveillance",
        trigger="reference_test_failed",
        packet_hash=second,
    )
    open_rows = [
        row
        for row in knowledge.queue.values()
        if row["item_id"] == item["canonical_key"]
        and row["trigger"] == "reference_test_failed"
        and row["status"] == "ouverte"
    ]
    assert len(open_rows) == 1
    assert open_rows[0]["packet_hash"] == second
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"
    try:
        knowledge._mark_for_review(
            item["canonical_key"],
            actor="surveillance",
            trigger="reference_test_failed",
            packet_hash="0" * 64,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("rafraîchissement avec empreinte périmée accepté")


def test_a_new_queue_entry_on_an_under_review_fiche_requires_the_packet_hash():
    knowledge, _library, document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _prove(knowledge, item, document)
    _validate(knowledge, item["canonical_key"])
    first = packet_digest(
        review_packet(knowledge, item["canonical_key"], actor="validation")
    )
    knowledge._mark_for_review(
        item["canonical_key"],
        actor="surveillance",
        trigger="reference_test_failed",
        packet_hash=first,
    )
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"
    before = {
        row["queue_id"]
        for row in knowledge.queue.values()
        if row["trigger"] == "method_version_changed"
    }
    try:
        knowledge._mark_for_review(
            item["canonical_key"],
            actor="surveillance",
            trigger="method_version_changed",
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "empreinte" in error.cause
    else:
        raise AssertionError("nouvelle file sans empreinte acceptée")
    assert {
        row["queue_id"]
        for row in knowledge.queue.values()
        if row["trigger"] == "method_version_changed"
    } == before
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"
    digest = packet_digest(
        review_packet(knowledge, item["canonical_key"], actor="validation")
    )
    try:
        knowledge._mark_for_review(
            item["canonical_key"],
            actor="surveillance",
            trigger="method_version_changed",
            packet_hash="0" * 64,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("nouvelle file avec empreinte périmée acceptée")
    assert {
        row["queue_id"]
        for row in knowledge.queue.values()
        if row["trigger"] == "method_version_changed"
    } == before
    knowledge._mark_for_review(
        item["canonical_key"],
        actor="surveillance",
        trigger="method_version_changed",
        packet_hash=digest,
    )
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"
    assert any(
        row["trigger"] == "method_version_changed" and row.get("packet_hash") == digest
        for row in knowledge.queue.values()
    )


def test_revalidation_alert_message_scans_expiry():
    knowledge, _library, document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.policy.test_vintage",
        item_type="parametre_date",
        nature="connaissance_reutilisable",
        title_fr="Millésime de test",
        title_en="Test vintage",
        statement="Constante datée de test ; aucune valeur économique n'est publiée ici.",
        limits="Uniquement pour le message.",
        scope={"jurisdiction": "test"},
        expires_on="2026-11-16",
    )
    _prove(knowledge, item, _eurostat(_library))
    _validate(knowledge, item["canonical_key"])
    digest = packet_digest(
        review_packet(knowledge, item["canonical_key"], actor="validation")
    )
    now = knowledge.governance.clock.now()
    reply = dispatch(
        knowledge,
        build_message(
            message_type="knowledge.revalidation.alert",
            message_id=new_object_id("msg-", now=now),
            task_id="task-202611170001",
            sent_at=iso_utc(now),
            sender="surveillance",
            payload={
                "trigger": "expiration",
                "packet_hashes": {item["canonical_key"]: digest},
            },
        ),
    )
    assert reply["payload"]["accepted"] is True
    assert knowledge.queue
    assert reply["payload"]["revalidation_queued"] == [
        {
            "item_id": item["canonical_key"],
            "queue_id": reply["payload"]["revalidation_queued"][0]["queue_id"],
            "trigger": "expiration",
            "packet_hash": digest,
        }
    ]
    validate("library_validation_result.v1.json", reply["payload"])


def test_validation_closes_open_revalidation_queue_entries():
    knowledge, _library, document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _prove(knowledge, item, document)
    _validate(knowledge, item["canonical_key"])
    digest = packet_digest(
        review_packet(knowledge, item["canonical_key"], actor="validation")
    )
    knowledge._mark_for_review(
        item["canonical_key"],
        actor="surveillance",
        trigger="source_updated",
        packet_hash=digest,
    )
    assert any(
        row["status"] == REVALIDATION_QUEUE_OPEN
        for row in knowledge.queue.values()
        if row["item_id"] == item["canonical_key"]
    )
    card_before = get_item(knowledge, item["canonical_key"], actor="investigation")
    assert "revalidation_alerts" in card_before
    digest = packet_digest(
        review_packet(knowledge, item["canonical_key"], actor="validation")
    )
    knowledge.decide_review(
        item["canonical_key"],
        actor="validation",
        decision="valider",
        checklist={key: True for key in CHECKLIST_KEYS},
        packet_hash=digest,
    )
    for row in knowledge.queue.values():
        if row["item_id"] == item["canonical_key"]:
            assert row["status"] == REVALIDATION_QUEUE_CLOSED
    card_after = get_item(knowledge, item["canonical_key"], actor="investigation")
    assert "revalidation_alerts" not in card_after
    assert "alerte de revalidation ouverte" not in card_after.get("warnings", [])


def test_review_decision_message_returns_closed_queue_ids():
    knowledge, _library, document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.cross_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité croisée",
        title_en="Cross elasticity",
        statement="Sens de la variation d'une demande quand le prix d'un autre bien change.",
    )
    _prove(knowledge, item, document)
    _validate(knowledge, item["canonical_key"])
    digest = packet_digest(
        review_packet(knowledge, item["canonical_key"], actor="validation")
    )
    knowledge._mark_for_review(
        item["canonical_key"],
        actor="surveillance",
        trigger="source_updated",
        packet_hash=digest,
    )
    queue_id = next(
        row["queue_id"]
        for row in knowledge.queue.values()
        if row["item_id"] == item["canonical_key"]
    )
    digest = packet_digest(
        review_packet(knowledge, item["canonical_key"], actor="validation")
    )
    now = knowledge.governance.clock.now()
    reply = dispatch(
        knowledge,
        build_message(
            message_type="knowledge.review.decision",
            message_id=new_object_id("msg-", now=now),
            task_id="task-202611170001",
            sent_at=iso_utc(now),
            sender="validation",
            payload={
                "item_id": item["canonical_key"],
                "decision": "valider",
                "checklist": {key: True for key in CHECKLIST_KEYS},
                "packet_hash": digest,
            },
        ),
    )
    assert reply["payload"]["accepted"] is True
    assert reply["payload"]["closed_queue_ids"] == [queue_id]
    validate("library_validation_result.v1.json", reply["payload"])


def test_complements_decision_leaves_revalidation_queue_open():
    knowledge, _library, document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.income_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-revenu",
        title_en="Income elasticity",
        statement="Sens de la variation de la demande quand le revenu change.",
    )
    _prove(knowledge, item, document)
    _validate(knowledge, item["canonical_key"])
    digest = packet_digest(
        review_packet(knowledge, item["canonical_key"], actor="validation")
    )
    knowledge._mark_for_review(
        item["canonical_key"],
        actor="surveillance",
        trigger="reference_test_failed",
        packet_hash=digest,
    )
    digest = packet_digest(
        review_packet(knowledge, item["canonical_key"], actor="validation")
    )
    knowledge.decide_review(
        item["canonical_key"],
        actor="validation",
        decision="complements",
        checklist={key: True for key in CHECKLIST_KEYS},
        packet_hash=digest,
    )
    assert knowledge.items[item["canonical_key"]]["status"] == "candidate"
    assert any(
        row["status"] == REVALIDATION_QUEUE_OPEN
        for row in knowledge.queue.values()
        if row["item_id"] == item["canonical_key"]
    )
