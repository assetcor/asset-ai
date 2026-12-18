from datetime import date, datetime, timezone

from asset_ia.akb.knowledge.interface import dispatch
from asset_ia.akb.knowledge.retrieve import get_item
from asset_ia.response.cite import render_citations
from asset_ia.akb.knowledge.review import (
    decide_matching_packet,
    packet_digest,
    render_review_html,
    review_packet,
)
from asset_ia.akb.knowledge.store import CHECKLIST_KEYS, CoreKnowledge
from asset_ia.akb.library.catalog import register_first_sources
from asset_ia.akb.library.store import ResearchLibrary
from asset_ia.clock import Clock, iso_utc
from asset_ia.errors import INPUT_INVALID, PRECONDITION_FAILED, AssetError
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
    return knowledge, library, document


def _fiche(knowledge, **overrides):
    fields = dict(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix, toutes choses égales par ailleurs.",
    )
    fields.update(overrides)
    return knowledge.create_item(**fields)


def _checklist(**overrides):
    payload = {key: True for key in CHECKLIST_KEYS}
    payload.update(overrides)
    return payload


def test_t_kn_01_full_cycle_elasticity_is_validated():
    knowledge, _library, document = _world()
    item = _fiche(knowledge)
    knowledge.attach_evidence(
        item["canonical_key"],
        actor="investigation",
        evidence_kind="document",
        target_id=document["document_id"],
        target_version=document["current_version_id"],
        role="definition",
    )
    queued = knowledge.submit_review(item["canonical_key"], actor="investigation")
    assert queued["status"] == "under_review"
    try:
        knowledge.decide_review(
            item["canonical_key"],
            actor="validation",
            decision="valider",
            checklist=_checklist(),
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "empreinte" in error.cause
    else:
        raise AssertionError("validation sans empreinte")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"
    digest = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    decided = knowledge.decide_review(
        item["canonical_key"],
        actor="validation",
        decision="valider",
        checklist=_checklist(),
        packet_hash=digest,
    )
    assert decided["status"] == "validated"
    version = knowledge.versions[decided["current_version_id"]]
    assert version["version_label"] == "v1.0"
    assert version["last_verified_on"] == "2026-11-17"
    actions = [event["action"] for event in knowledge.governance.journal.events]
    assert "knowledge.review.decision" in actions
    decision = next(
        event for event in knowledge.governance.journal.events if event["action"] == "knowledge.review.decision"
    )
    assert "dissent" not in decision["details"]
    assert decision["details"]["packet_hash"] == digest
    assert get_item(knowledge, item["canonical_key"], actor="investigation")["cited_digest"] == digest


def test_t_kn_03_proposer_cannot_validate():
    knowledge, _library, document = _world()
    item = _fiche(knowledge)
    knowledge.attach_evidence(
        item["canonical_key"],
        actor="investigation",
        evidence_kind="document",
        target_id=document["document_id"],
        target_version=document["current_version_id"],
        role="soutient",
    )
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    try:
        knowledge.decide_review(
            item["canonical_key"],
            actor="investigation",
            decision="valider",
            checklist=_checklist(),
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "KC-10" in error.cause
    else:
        raise AssertionError("proposant a validé")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"


def test_t_kn_04_unknown_evidence_is_refused():
    knowledge, _library, _document = _world()
    item = _fiche(knowledge)
    try:
        knowledge.attach_evidence(
            item["canonical_key"],
            actor="investigation",
            evidence_kind="document",
            target_id="doc-2026-000000",
            target_version="doc-2026-000000-v1",
            role="soutient",
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "KC-05" in error.cause
    else:
        raise AssertionError("lien de preuve inexistant accepté")
    # KP-03 : preuve résolue ; référence inventée refusée.


def test_incomplete_checklist_cannot_validate():
    knowledge, _library, document = _world()
    item = _fiche(knowledge)
    knowledge.attach_evidence(
        item["canonical_key"],
        actor="investigation",
        evidence_kind="document",
        target_id=document["document_id"],
        target_version=document["current_version_id"],
        role="soutient",
    )
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    try:
        knowledge.decide_review(
            item["canonical_key"],
            actor="validation",
            decision="valider",
            checklist=_checklist(limites=False),
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "KC-17" in error.cause
    else:
        raise AssertionError("checklist incomplète acceptée")


def test_submit_without_evidence_is_refused():
    knowledge, _library, _document = _world()
    item = _fiche(knowledge)
    try:
        knowledge.submit_review(item["canonical_key"], actor="investigation")
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "KC-05" in error.cause
    else:
        raise AssertionError("revue sans preuve acceptée")


def test_knowledge_review_decision_message():
    knowledge, _library, document = _world()
    item = _fiche(knowledge)
    knowledge.attach_evidence(
        item["canonical_key"],
        actor="investigation",
        evidence_kind="document",
        target_id=document["document_id"],
        target_version=document["current_version_id"],
        role="definition",
    )
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    now = knowledge.governance.clock.now()
    try:
        dispatch(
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
                    "checklist": _checklist(),
                },
            ),
        )
    except AssetError as error:
        assert error.code == INPUT_INVALID
    else:
        raise AssertionError("décision sans empreinte")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"
    digest = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    try:
        dispatch(
            knowledge,
            build_message(
                message_type="knowledge.review.decision",
                message_id=new_object_id("msg-", now=now),
                task_id="task-202611170002",
                sent_at=iso_utc(now),
                sender="validation",
                payload={
                    "item_id": item["canonical_key"],
                    "decision": "valider",
                    "checklist": _checklist(),
                    "packet_hash": "0" * 64,
                },
            ),
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte périmée acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"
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
                "checklist": _checklist(),
                "packet_hash": digest,
            },
        ),
    )
    assert reply["payload"]["accepted"] is True
    assert knowledge.items[item["canonical_key"]]["status"] == "validated"
    review = knowledge.reviews[knowledge.items[item["canonical_key"]]["current_review_id"]]
    assert review["packet_hash"] == digest
    decision = next(
        event
        for event in knowledge.governance.journal.events
        if event["action"] == "knowledge.review.decision"
    )
    assert decision["details"]["packet_hash"] == digest


def test_the_read_card_shows_the_cited_digest():
    knowledge, _library, document = _world()
    item = _fiche(knowledge)
    knowledge.attach_evidence(
        item["canonical_key"],
        actor="investigation",
        evidence_kind="document",
        target_id=document["document_id"],
        target_version=document["current_version_id"],
        role="definition",
    )
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    digest = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    decide_matching_packet(
        knowledge,
        item["canonical_key"],
        actor="validation",
        decision="valider",
        checklist=_checklist(),
        packet_hash=digest,
    )
    card = get_item(knowledge, item["canonical_key"], actor="investigation")
    assert card["cited_digest"] == digest
    assert card["packet_digest"] != digest
    assert "empreinte citée différente du paquet courant" not in card["warnings"]
    rendered = render_citations(knowledge, [item["canonical_key"]], actor="response")
    assert f"Empreinte citée : <code>{digest}</code>" in rendered["html"]
    assert "Le statut a changé depuis la décision." in rendered["html"]
    assert "différente du paquet courant" not in rendered["html"]
    before = len(knowledge.relations)
    other = _fiche(
        knowledge,
        canonical_key="ck.demand.other_definition",
        title_fr="Autre définition",
        title_en="Other definition",
        statement="Énoncé distinct, sans chiffre.",
    )
    try:
        knowledge.add_relation(
            actor="investigation",
            from_item=other["canonical_key"],
            to_item=item["canonical_key"],
            relation="supports",
            note="Lien ajouté après la décision.",
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "hors candidate" in error.cause
    else:
        raise AssertionError("relation ajoutée après validation")
    assert len(knowledge.relations) == before
    knowledge.revise_item(
        item["canonical_key"],
        actor="investigation",
        statement="Rapport des variations relatives de quantité et de prix, à périmètre constant.",
        change_reason="Précision de portée.",
        packet_hash=packet_digest(
            review_packet(knowledge, item["canonical_key"], actor="validation")
        ),
    )
    changed = get_item(knowledge, item["canonical_key"], actor="investigation")
    assert changed["cited_digest"] == digest
    assert changed["packet_digest"] != digest
    assert "empreinte citée différente du paquet courant" in changed["warnings"]
    again = render_citations(knowledge, [item["canonical_key"]], actor="response")
    assert digest in again["html"]
    assert changed["packet_digest"] in again["html"]
    assert "Empreinte citée différente du paquet courant." in again["html"]
    assert "Le statut a changé depuis la décision." not in again["html"]


def test_contrary_evidence_requires_dissent_before_validation():
    knowledge, _library, document = _world()
    item = _fiche(knowledge)
    for role in ("soutient", "contredit"):
        knowledge.attach_evidence(
            item["canonical_key"],
            actor="investigation",
            evidence_kind="document",
            target_id=document["document_id"],
            target_version=document["current_version_id"],
            role=role,
        )
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    try:
        knowledge.decide_review(
            item["canonical_key"],
            actor="validation",
            decision="valider",
            checklist=_checklist(),
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "avis divergent" in error.cause
    else:
        raise AssertionError("validation sans avis divergent")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"
    assert "Preuves contraires" in render_review_html(knowledge, actor="validation")
    knowledge.decide_review(
        item["canonical_key"],
        actor="validation",
        decision="valider",
        checklist=_checklist(),
        dissent="La preuve contraire vise un autre périmètre.",
        packet_hash=packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation")),
    )
    assert knowledge.items[item["canonical_key"]]["status"] == "validated"
    card = get_item(knowledge, item["canonical_key"], actor="investigation")
    assert card["dissent"] == "La preuve contraire vise un autre périmètre."
    assert "empreinte citée différente du paquet courant" not in card["warnings"]
    decision = next(
        event
        for event in knowledge.governance.journal.events
        if event["action"] == "knowledge.review.decision"
    )
    assert decision["details"]["dissent"] == card["dissent"]


def test_evidence_is_refused_once_the_fiche_leaves_candidate():
    knowledge, _library, document = _world()
    item = _fiche(knowledge)
    fields = dict(
        actor="investigation",
        evidence_kind="document",
        target_id=document["document_id"],
        target_version=document["current_version_id"],
        role="definition",
    )
    knowledge.attach_evidence(item["canonical_key"], **fields)
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    before = len(knowledge.evidence)
    try:
        knowledge.attach_evidence(item["canonical_key"], **fields)
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "hors candidate" in error.cause
    else:
        raise AssertionError("preuve ajoutée en revue")
    assert len(knowledge.evidence) == before
    knowledge.decide_review(
        item["canonical_key"],
        actor="validation",
        decision="complements",
        checklist={key: False for key in CHECKLIST_KEYS},
        packet_hash=packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation")),
    )
    knowledge.attach_evidence(item["canonical_key"], **fields)
    assert len(knowledge.evidence) == before + 1
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    knowledge.decide_review(
        item["canonical_key"],
        actor="validation",
        decision="valider",
        checklist=_checklist(),
        packet_hash=packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation")),
    )
    try:
        knowledge.attach_evidence(item["canonical_key"], **fields)
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "hors candidate" in error.cause
    else:
        raise AssertionError("preuve ajoutée après validation")
    assert knowledge.items[item["canonical_key"]]["status"] == "validated"


def test_a_relation_is_refused_while_a_fiche_is_under_review():
    knowledge, _library, document = _world()
    item = _fiche(knowledge)
    other = _fiche(
        knowledge,
        canonical_key="ck.demand.other_definition",
        title_fr="Autre définition",
        title_en="Other definition",
        statement="Énoncé distinct, sans chiffre.",
    )
    knowledge.attach_evidence(
        item["canonical_key"],
        actor="investigation",
        evidence_kind="document",
        target_id=document["document_id"],
        target_version=document["current_version_id"],
        role="soutient",
    )
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    before = len(knowledge.relations)
    try:
        knowledge.add_relation(
            actor="investigation",
            from_item=other["canonical_key"],
            to_item=item["canonical_key"],
            relation="supports",
            note="Lien ajouté trop tard.",
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "pendant la revue" in error.cause
    else:
        raise AssertionError("relation ajoutée pendant la revue")
    assert len(knowledge.relations) == before
    knowledge.decide_review(
        item["canonical_key"],
        actor="validation",
        decision="complements",
        checklist={key: False for key in CHECKLIST_KEYS},
        packet_hash=packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation")),
    )
    knowledge.add_relation(
        actor="investigation",
        from_item=other["canonical_key"],
        to_item=item["canonical_key"],
        relation="supports",
        note="Lien ajouté après complément.",
    )
    assert len(knowledge.relations) == before + 1


def test_a_contradicts_relation_requires_dissent():
    knowledge, _library, document = _world()
    item = _fiche(knowledge)
    other = _fiche(
        knowledge,
        canonical_key="ck.demand.other_definition",
        title_fr="Autre définition",
        title_en="Other definition",
        statement="Énoncé distinct, sans chiffre.",
    )
    knowledge.attach_evidence(
        item["canonical_key"],
        actor="investigation",
        evidence_kind="document",
        target_id=document["document_id"],
        target_version=document["current_version_id"],
        role="soutient",
    )
    knowledge.add_relation(
        actor="investigation",
        from_item=other["canonical_key"],
        to_item=item["canonical_key"],
        relation="contradicts",
        note="Les deux énoncés ne portent pas sur le même périmètre.",
    )
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    try:
        knowledge.decide_review(
            item["canonical_key"],
            actor="validation",
            decision="valider",
            checklist=_checklist(),
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "avis divergent" in error.cause
    else:
        raise AssertionError("validation sans avis divergent")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"


def test_a_complement_or_a_rejection_cites_the_packet():
    knowledge, _library, document = _world()
    item = _fiche(knowledge)
    knowledge.attach_evidence(
        item["canonical_key"],
        actor="investigation",
        evidence_kind="document",
        target_id=document["document_id"],
        target_version=document["current_version_id"],
        role="definition",
    )
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    digest = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    for decision in ("complements", "rejeter"):
        try:
            knowledge.decide_review(
                item["canonical_key"],
                actor="validation",
                decision=decision,
                checklist={key: False for key in CHECKLIST_KEYS},
            )
        except AssetError as error:
            assert error.code == PRECONDITION_FAILED
            assert "empreinte" in error.cause
        else:
            raise AssertionError(f"{decision} sans empreinte")
        assert knowledge.items[item["canonical_key"]]["status"] == "under_review"
    decided = knowledge.decide_review(
        item["canonical_key"],
        actor="validation",
        decision="rejeter",
        checklist={key: False for key in CHECKLIST_KEYS},
        packet_hash=digest,
    )
    assert decided["status"] == "rejected"
    card = get_item(knowledge, item["canonical_key"], actor="investigation")
    assert card["cited_digest"] == digest
