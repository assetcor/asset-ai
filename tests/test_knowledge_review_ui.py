from datetime import date, datetime, timezone
from dataclasses import replace
from decimal import Decimal
import hashlib

from asset_ia.akb.knowledge.retrieve import get_item
from asset_ia.akb.knowledge.review import (
    _implementation_line,
    _question_line,
    _exclusion_line,
    _method_family,
    _method_level,
    _method_usage,
    _method_limitations,
    _method_alternatives,
    _method_preconditions,
    _embedding_stale,
    _embedding_model,
    _linked_level_line,
    _linked_title,
    _linked_statement,
    _linked_aliases,
    _linked_created_at,
    _linked_declared_method,
    _linked_source_gate_line,
    _linked_declared_cases,
    _linked_controls,
    _linked_checklist,
    _linked_checklist_line,
    _linked_divergences,
    _linked_source_update,
    _linked_contest_reason,
    _linked_deprecation_reason,
    _linked_replacement,
    _linked_replacement_line,
    _linked_dissent,
    _linked_decided_at,
    _linked_decision,
    decide_matching_packet,
    packet_digest,
    render_review_html,
    review_packet,
    review_queue,
)
from asset_ia.akb.knowledge.store import CHECKLIST_KEYS, CoreKnowledge
from asset_ia.akb.library.catalog import register_first_sources, register_institutional_sources
from asset_ia.akb.library.store import ResearchLibrary
from asset_ia.aqe.registry import default_registry
from asset_ia.aqe.spec import Precondition
from asset_ia.clock import Clock
from asset_ia.errors import PRECONDITION_FAILED, AssetError
from asset_ia.governance import Governance
from asset_ia.governance.hashing import fingerprint
from asset_ia.response.cite import render_citations
from asset_ia.source_data.store import SourceData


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


def _attach(knowledge, item, document):
    knowledge.attach_evidence(
        item["canonical_key"],
        actor="investigation",
        evidence_kind="document",
        target_id=document["document_id"],
        target_version=document["current_version_id"],
        role="definition",
    )


def test_review_html_shows_open_revalidation_alerts_with_their_packet_hash():
    knowledge, document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, item, document)
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    assert "File de revalidation" not in render_review_html(knowledge, actor="validation")
    digest = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    knowledge._mark_for_review(
        item["canonical_key"],
        actor="surveillance",
        trigger="reference_test_failed",
        packet_hash=digest,
    )
    html = render_review_html(knowledge, actor="validation")
    assert "File de revalidation" in html
    assert "reference_test_failed" in html
    assert digest in html
    cited = render_citations(knowledge, [item["canonical_key"]], actor="response")
    assert "File de revalidation" in cited["html"]
    assert digest in cited["html"]
    assert "alerte de revalidation ouverte" in cited["warnings"]
    assert cited["citations"][0]["revalidation_alerts"] == [
        {
            "queue_id": cited["citations"][0]["revalidation_alerts"][0]["queue_id"],
            "trigger": "reference_test_failed",
            "packet_hash": digest,
        }
    ]
    assert cited["citations"][0]["as_fact"] is False


def test_review_queue_lists_under_review_before_candidate_and_critique_first():
    knowledge, document = _world()
    definition = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, definition, document)
    knowledge.submit_review(definition["canonical_key"], actor="investigation")
    knowledge.create_item(
        actor="investigation",
        canonical_key="ck.ops.gold_no_invented_figures",
        item_type="regle_operationnelle",
        nature="connaissance_reutilisable",
        title_fr="Aucun chiffre inventé",
        title_en="No invented figures",
        statement="Tout calcul est exécuté par l'AQE.",
        limits="Ne s'applique qu'aux restitutions chiffrées.",
    )
    queue = review_queue(knowledge, actor="validation")
    assert [row["canonical_key"] for row in queue] == [
        "ck.demand.price_elasticity",
        "ck.ops.gold_no_invented_figures",
    ]
    assert queue[0]["status"] == "under_review"
    assert queue[1]["status"] == "candidate"
    assert queue[1]["priority"] == 1


def test_a_used_definition_is_listed_before_the_method():
    knowledge, document = _world()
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
    _attach(knowledge, definition, document)
    _attach(knowledge, method, document)
    knowledge.add_relation(
        actor="investigation",
        from_item=method["canonical_key"],
        to_item=definition["canonical_key"],
        relation="uses",
        note="La méthode utilise la définition.",
    )
    knowledge.submit_review(definition["canonical_key"], actor="investigation")
    knowledge.submit_review(method["canonical_key"], actor="investigation")
    keys = [row["canonical_key"] for row in review_queue(knowledge, actor="validation")]
    assert keys == ["ck.demand.price_elasticity", "ck.demand.elasticity_method"]


def test_an_unresolved_dependency_changes_the_packet_digest():
    knowledge, document = _world()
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
    _attach(knowledge, definition, document)
    _attach(knowledge, method, document)
    knowledge.add_relation(
        actor="investigation",
        from_item=method["canonical_key"],
        to_item=definition["canonical_key"],
        relation="uses",
        note="La méthode utilise la définition.",
    )
    knowledge.submit_review(definition["canonical_key"], actor="investigation")
    knowledge.submit_review(method["canonical_key"], actor="investigation")
    packet = review_packet(knowledge, method["canonical_key"], actor="validation")
    assert packet["relations"] == [
        {
            "relation": "uses",
            "direction": "vers",
            "other": "ck.demand.price_elasticity",
            "resolved": False,
            "version": "v1.0",
            "status": "under_review",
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
    incoming = review_packet(knowledge, definition["canonical_key"], actor="validation")
    assert "resolved" not in incoming["relations"][0]
    first = packet_digest(packet)
    html = render_review_html(knowledge, actor="validation")
    assert "dépendance non résolue" in html
    knowledge.items[definition["canonical_key"]]["status"] = "validated"
    revised = review_packet(knowledge, method["canonical_key"], actor="validation")
    assert revised["relations"][0]["resolved"] is True
    assert packet_digest(revised) != first
    assert "dépendance non résolue" not in render_review_html(knowledge, actor="validation")


def test_a_linked_status_enters_the_digest_while_the_dependency_stays_unresolved():
    knowledge, document = _world()
    definition = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, definition, document)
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
    _attach(knowledge, method, document)
    knowledge.add_relation(
        actor="investigation",
        from_item=method["canonical_key"],
        to_item=definition["canonical_key"],
        relation="uses",
    )
    knowledge.submit_review(definition["canonical_key"], actor="investigation")
    knowledge.submit_review(method["canonical_key"], actor="investigation")
    before = packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation"))
    html = render_review_html(knowledge, actor="validation")
    assert " — statut under_review" in html
    assert " — dépendance non résolue" in html
    cited = render_citations(knowledge, [method["canonical_key"]], actor="response")
    assert " — statut under_review" in cited["html"]
    knowledge.items[definition["canonical_key"]]["status"] = "s2"
    try:
        render_review_html(knowledge, actor="validation")
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "chiffre" in error.cause
    else:
        raise AssertionError("statut chiffré affiché")
    knowledge.items[definition["canonical_key"]]["status"] = "contested"
    after = packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation"))
    assert after != before
    html = render_review_html(knowledge, actor="validation")
    assert " — statut contested" in html
    assert " — dépendance non résolue" in html
    assert after in html
    cited = render_citations(knowledge, [method["canonical_key"]], actor="response")
    assert " — statut contested" in cited["html"]
    incoming = review_packet(knowledge, definition["canonical_key"], actor="validation")
    assert incoming["relations"][0]["status"] == "under_review"
    knowledge.items[definition["canonical_key"]]["status"] = "under_review"
    assert packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation")) == before
    knowledge.items[definition["canonical_key"]]["status"] = "contested"
    try:
        decide_matching_packet(
            knowledge,
            method["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans le statut lié acceptée")
    assert knowledge.items[method["canonical_key"]]["status"] == "under_review"


def test_a_linked_level_enters_the_digest_when_it_differs():
    knowledge, document = _world()
    definition = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, definition, document)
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
    _attach(knowledge, method, document)
    knowledge.add_relation(
        actor="investigation",
        from_item=method["canonical_key"],
        to_item=definition["canonical_key"],
        relation="uses",
    )
    knowledge.submit_review(definition["canonical_key"], actor="investigation")
    knowledge.submit_review(method["canonical_key"], actor="investigation")
    before = packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation"))
    html = render_review_html(knowledge, actor="validation")
    assert " — niveau-lié leger" in html
    assert " — niveau leger" in html
    cited = render_citations(knowledge, [method["canonical_key"]], actor="response")
    assert " — niveau-lié leger" in cited["html"]
    knowledge.items[definition["canonical_key"]]["validation_level"] = "standard"
    same = packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation"))
    assert same != before
    assert "niveau-lié" not in render_review_html(knowledge, actor="validation")
    try:
        _linked_level_line({"linked_level": "n2"}, "un chiffre est entré dans l'écran de revue")
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "chiffre" in error.cause
    else:
        raise AssertionError("niveau lié chiffré affiché")
    knowledge.items[definition["canonical_key"]]["validation_level"] = "fort"
    after = packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation"))
    assert after != same
    html = render_review_html(knowledge, actor="validation")
    assert " — niveau-lié fort" in html
    assert after in html
    cited = render_citations(knowledge, [method["canonical_key"]], actor="response")
    assert " — niveau-lié fort" in cited["html"]
    knowledge.items[definition["canonical_key"]]["validation_level"] = "leger"
    assert packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation")) == before
    knowledge.items[definition["canonical_key"]]["validation_level"] = "fort"
    try:
        decide_matching_packet(
            knowledge,
            method["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans le niveau lié acceptée")
    assert knowledge.items[method["canonical_key"]]["status"] == "under_review"


def test_a_linked_expiry_enters_the_digest_when_it_is_set():
    knowledge, document = _world()
    definition = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, definition, document)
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
    _attach(knowledge, method, document)
    knowledge.add_relation(
        actor="investigation",
        from_item=method["canonical_key"],
        to_item=definition["canonical_key"],
        relation="uses",
    )
    knowledge.submit_review(definition["canonical_key"], actor="investigation")
    knowledge.submit_review(method["canonical_key"], actor="investigation")
    version = knowledge.versions[definition["current_version_id"]]
    before = packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation"))
    assert "échéance-liée" not in render_review_html(knowledge, actor="validation")
    version["expires_on"] = ""
    assert packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation")) == before
    version["expires_on"] = "2027-03-01"
    after = packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation"))
    assert after != before
    html = render_review_html(knowledge, actor="validation")
    assert " — échéance-liée 2027-03-01" in html
    assert "T21:00:00Z" not in html
    assert after in html
    cited = render_citations(knowledge, [method["canonical_key"]], actor="response")
    assert " — échéance-liée 2027-03-01" in cited["html"]
    assert "T21:00:00Z" not in cited["html"]
    version["expires_on"] = "2027-03-01T21:00:00Z"
    try:
        render_review_html(knowledge, actor="validation")
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "échéance" in error.cause
    else:
        raise AssertionError("échéance liée illisible affichée")
    version["expires_on"] = "2027-06-01"
    spanned = packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation"))
    assert spanned != after
    assert " — échéance-liée 2027-06-01" in render_review_html(knowledge, actor="validation")
    version["expires_on"] = None
    assert packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation")) == before
    version["expires_on"] = "2027-03-01"
    try:
        decide_matching_packet(
            knowledge,
            method["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans l'échéance liée acceptée")
    assert knowledge.items[method["canonical_key"]]["status"] == "under_review"


def test_a_linked_verification_date_enters_the_digest_when_it_is_set():
    knowledge, document = _world()
    definition = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, definition, document)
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
    _attach(knowledge, method, document)
    knowledge.add_relation(
        actor="investigation",
        from_item=method["canonical_key"],
        to_item=definition["canonical_key"],
        relation="uses",
    )
    knowledge.submit_review(definition["canonical_key"], actor="investigation")
    knowledge.submit_review(method["canonical_key"], actor="investigation")
    version = knowledge.versions[definition["current_version_id"]]
    before = packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation"))
    assert "vérification-liée" not in render_review_html(knowledge, actor="validation")
    version["last_verified_on"] = ""
    assert packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation")) == before
    version["last_verified_on"] = "2026-11-17"
    after = packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation"))
    assert after != before
    html = render_review_html(knowledge, actor="validation")
    assert " — vérification-liée 2026-11-17" in html
    assert "T21:00:00Z" not in html
    assert after in html
    cited = render_citations(knowledge, [method["canonical_key"]], actor="response")
    assert " — vérification-liée 2026-11-17" in cited["html"]
    assert "T21:00:00Z" not in cited["html"]
    version["last_verified_on"] = "2026-11-17T21:00:00Z"
    try:
        render_review_html(knowledge, actor="validation")
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "vérification" in error.cause
    else:
        raise AssertionError("vérification liée illisible affichée")
    version["last_verified_on"] = "2026-06-01"
    spanned = packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation"))
    assert spanned != after
    assert " — vérification-liée 2026-06-01" in render_review_html(knowledge, actor="validation")
    version["last_verified_on"] = None
    assert packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation")) == before
    version["last_verified_on"] = "2026-11-17"
    try:
        decide_matching_packet(
            knowledge,
            method["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans la vérification liée acceptée")
    assert knowledge.items[method["canonical_key"]]["status"] == "under_review"


def test_a_stale_linked_translation_enters_the_digest():
    knowledge, document = _world()
    definition = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, definition, document)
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
    _attach(knowledge, method, document)
    knowledge.add_relation(
        actor="investigation",
        from_item=method["canonical_key"],
        to_item=definition["canonical_key"],
        relation="uses",
    )
    knowledge.submit_review(definition["canonical_key"], actor="investigation")
    knowledge.submit_review(method["canonical_key"], actor="investigation")
    version = knowledge.versions[definition["current_version_id"]]
    before = packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation"))
    assert "traduction liée périmée" not in render_review_html(knowledge, actor="validation")
    version["translation_stale"] = False
    assert packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation")) == before
    version["translation_stale"] = "oui"
    try:
        render_review_html(knowledge, actor="validation")
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "traduction" in error.cause
    else:
        raise AssertionError("état de traduction illisible affiché")
    version["translation_stale"] = True
    after = packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation"))
    assert after != before
    html = render_review_html(knowledge, actor="validation")
    assert " — traduction liée périmée" in html
    assert " — dépendance non résolue" in html
    assert after in html
    cited = render_citations(knowledge, [method["canonical_key"]], actor="response")
    assert " — traduction liée périmée" in cited["html"]
    version["translation_stale"] = False
    assert packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation")) == before
    version["translation_stale"] = True
    try:
        decide_matching_packet(
            knowledge,
            method["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans la traduction liée acceptée")
    assert knowledge.items[method["canonical_key"]]["status"] == "under_review"


def test_a_native_linked_english_title_enters_the_digest():
    knowledge, document = _world()
    definition = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, definition, document)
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
    _attach(knowledge, method, document)
    knowledge.add_relation(
        actor="investigation",
        from_item=method["canonical_key"],
        to_item=definition["canonical_key"],
        relation="uses",
    )
    knowledge.submit_review(definition["canonical_key"], actor="investigation")
    knowledge.submit_review(method["canonical_key"], actor="investigation")
    version = knowledge.versions[definition["current_version_id"]]
    before = packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation"))
    assert "titre-anglais-lié" not in render_review_html(knowledge, actor="validation")
    version["title_en_is_translation"] = True
    assert packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation")) == before
    version["title_en_is_translation"] = "non"
    try:
        render_review_html(knowledge, actor="validation")
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "titre" in error.cause
    else:
        raise AssertionError("état de titre illisible affiché")
    version["title_en_is_translation"] = False
    after = packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation"))
    assert after != before
    html = render_review_html(knowledge, actor="validation")
    assert " — titre-anglais-lié d'origine" in html
    assert " — dépendance non résolue" in html
    assert after in html
    cited = render_citations(knowledge, [method["canonical_key"]], actor="response")
    assert " — titre-anglais-lié d'origine" in cited["html"]
    version["title_en_is_translation"] = True
    assert packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation")) == before
    version["title_en_is_translation"] = False
    try:
        decide_matching_packet(
            knowledge,
            method["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans le titre anglais lié acceptée")
    assert knowledge.items[method["canonical_key"]]["status"] == "under_review"


def test_a_linked_revision_reason_enters_the_digest_when_it_is_set():
    knowledge, document = _world()
    definition = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, definition, document)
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
    _attach(knowledge, method, document)
    knowledge.add_relation(
        actor="investigation",
        from_item=method["canonical_key"],
        to_item=definition["canonical_key"],
        relation="uses",
    )
    knowledge.submit_review(definition["canonical_key"], actor="investigation")
    knowledge.submit_review(method["canonical_key"], actor="investigation")
    version = knowledge.versions[definition["current_version_id"]]
    before = packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation"))
    assert "motif-lié" not in render_review_html(knowledge, actor="validation")
    version["change_reason"] = "  "
    assert packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation")) == before
    version["change_reason"] = "Précision de portée"
    after = packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation"))
    assert after != before
    html = render_review_html(knowledge, actor="validation")
    assert " — motif-lié « Précision de portée. »" in html
    assert " — dépendance non résolue" in html
    assert after in html
    cited = render_citations(knowledge, [method["canonical_key"]], actor="response")
    assert " — motif-lié « Précision de portée. »" in cited["html"]
    version["change_reason"] = "Correction de portée"
    spanned = packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation"))
    assert spanned != after
    assert " — motif-lié « Correction de portée. »" in render_review_html(knowledge, actor="validation")
    version["change_reason"] = "portée 2"
    try:
        render_review_html(knowledge, actor="validation")
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "chiffre" in error.cause
    else:
        raise AssertionError("motif lié chiffré affiché")
    version["change_reason"] = None
    assert packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation")) == before
    version["change_reason"] = "Précision de portée"
    try:
        decide_matching_packet(
            knowledge,
            method["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans le motif lié acceptée")
    assert knowledge.items[method["canonical_key"]]["status"] == "under_review"


def test_a_linked_language_enters_the_digest_when_it_differs():
    knowledge, document = _world()
    definition = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, definition, document)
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
    _attach(knowledge, method, document)
    knowledge.add_relation(
        actor="investigation",
        from_item=method["canonical_key"],
        to_item=definition["canonical_key"],
        relation="uses",
    )
    knowledge.submit_review(definition["canonical_key"], actor="investigation")
    knowledge.submit_review(method["canonical_key"], actor="investigation")
    version = knowledge.versions[definition["current_version_id"]]
    before = packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation"))
    assert "langue-liée" not in render_review_html(knowledge, actor="validation")
    version["canonical_language"] = "fr"
    assert packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation")) == before
    version["canonical_language"] = "en"
    after = packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation"))
    assert after != before
    html = render_review_html(knowledge, actor="validation")
    assert " — langue-liée en" in html
    assert " — dépendance non résolue" in html
    assert after in html
    cited = render_citations(knowledge, [method["canonical_key"]], actor="response")
    assert " — langue-liée en" in cited["html"]
    version["canonical_language"] = "de"
    spanned = packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation"))
    assert spanned != after
    assert " — langue-liée de" in render_review_html(knowledge, actor="validation")
    version["canonical_language"] = "e2"
    try:
        render_review_html(knowledge, actor="validation")
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "chiffre" in error.cause
    else:
        raise AssertionError("langue liée chiffrée affichée")
    version["canonical_language"] = 2
    try:
        render_review_html(knowledge, actor="validation")
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "langue" in error.cause
    else:
        raise AssertionError("langue liée illisible affichée")
    version["canonical_language"] = "fr"
    assert packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation")) == before
    version["canonical_language"] = "en"
    try:
        decide_matching_packet(
            knowledge,
            method["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans la langue liée acceptée")
    assert knowledge.items[method["canonical_key"]]["status"] == "under_review"


def test_a_linked_scope_enters_the_digest_when_it_is_set():
    knowledge, document = _world()
    definition = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, definition, document)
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
    _attach(knowledge, method, document)
    knowledge.add_relation(
        actor="investigation",
        from_item=method["canonical_key"],
        to_item=definition["canonical_key"],
        relation="uses",
    )
    knowledge.submit_review(definition["canonical_key"], actor="investigation")
    knowledge.submit_review(method["canonical_key"], actor="investigation")
    version = knowledge.versions[definition["current_version_id"]]
    before = packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation"))
    assert "portée-liée" not in render_review_html(knowledge, actor="validation")
    version["scope"] = {"country": "", "period": None}
    assert packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation")) == before
    version["scope"] = {"country": "FR", "period": ""}
    after = packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation"))
    assert after != before
    html = render_review_html(knowledge, actor="validation")
    assert " — portée-liée country=FR." in html
    assert "period" not in html
    assert " — dépendance non résolue" in html
    assert after in html
    cited = render_citations(knowledge, [method["canonical_key"]], actor="response")
    assert " — portée-liée country=FR." in cited["html"]
    version["scope"] = {"market": "EA"}
    spanned = packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation"))
    assert spanned != after
    assert " — portée-liée market=EA." in render_review_html(knowledge, actor="validation")
    version["scope"] = {"country": "F2"}
    try:
        render_review_html(knowledge, actor="validation")
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "chiffre" in error.cause
    else:
        raise AssertionError("portée liée chiffrée affichée")
    version["scope"] = None
    assert packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation")) == before
    version["scope"] = {"country": "FR"}
    try:
        decide_matching_packet(
            knowledge,
            method["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans la portée liée acceptée")
    assert knowledge.items[method["canonical_key"]]["status"] == "under_review"


def test_a_linked_uncertainty_enters_the_digest_when_it_is_set():
    knowledge, document = _world()
    definition = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, definition, document)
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
    _attach(knowledge, method, document)
    knowledge.add_relation(
        actor="investigation",
        from_item=method["canonical_key"],
        to_item=definition["canonical_key"],
        relation="uses",
    )
    knowledge.submit_review(definition["canonical_key"], actor="investigation")
    knowledge.submit_review(method["canonical_key"], actor="investigation")
    version = knowledge.versions[definition["current_version_id"]]
    before = packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation"))
    assert "incertitude-liée" not in render_review_html(knowledge, actor="validation")
    version["uncertainties"] = "  "
    assert packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation")) == before
    version["uncertainties"] = "Intervalle non chiffré"
    after = packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation"))
    assert after != before
    html = render_review_html(knowledge, actor="validation")
    assert " — incertitude-liée « Intervalle non chiffré. »" in html
    assert " — dépendance non résolue" in html
    assert after in html
    cited = render_citations(knowledge, [method["canonical_key"]], actor="response")
    assert " — incertitude-liée « Intervalle non chiffré. »" in cited["html"]
    version["uncertainties"] = "Fourchette non chiffrée"
    spanned = packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation"))
    assert spanned != after
    assert " — incertitude-liée « Fourchette non chiffrée. »" in render_review_html(
        knowledge, actor="validation"
    )
    version["uncertainties"] = "écart 1"
    try:
        render_review_html(knowledge, actor="validation")
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "chiffre" in error.cause
    else:
        raise AssertionError("incertitude liée chiffrée affichée")
    version["uncertainties"] = None
    assert packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation")) == before
    version["uncertainties"] = "Intervalle non chiffré"
    try:
        decide_matching_packet(
            knowledge,
            method["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans l'incertitude liée acceptée")
    assert knowledge.items[method["canonical_key"]]["status"] == "under_review"


def test_a_linked_impact_enters_the_digest_when_it_is_written():
    knowledge, document = _world()
    definition = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, definition, document)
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
    _attach(knowledge, method, document)
    knowledge.add_relation(
        actor="investigation",
        from_item=method["canonical_key"],
        to_item=definition["canonical_key"],
        relation="uses",
    )
    knowledge.submit_review(definition["canonical_key"], actor="investigation")
    knowledge.submit_review(method["canonical_key"], actor="investigation")
    version = knowledge.versions[definition["current_version_id"]]
    before = packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation"))
    assert "impact-lié" not in render_review_html(knowledge, actor="validation")
    version["impact"] = []
    empty = packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation"))
    assert empty != before
    html = render_review_html(knowledge, actor="validation")
    assert " — impact-lié aucun." in html
    assert " — dépendance non résolue" in html
    cited = render_citations(knowledge, [method["canonical_key"]], actor="response")
    assert " — impact-lié aucun." in cited["html"]
    version["impact"] = ["ck.demand.quantity", "ck.demand.price"]
    after = packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation"))
    assert after != empty
    html = render_review_html(knowledge, actor="validation")
    assert " — impact-lié ck.demand.price, ck.demand.quantity." in html
    assert after in html
    cited = render_citations(knowledge, [method["canonical_key"]], actor="response")
    assert " — impact-lié ck.demand.price, ck.demand.quantity." in cited["html"]
    version["impact"] = "oui"
    try:
        render_review_html(knowledge, actor="validation")
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "impact" in error.cause
    else:
        raise AssertionError("impact lié illisible affiché")
    version.pop("impact", None)
    assert packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation")) == before
    version["impact"] = ["ck.demand.price"]
    try:
        decide_matching_packet(
            knowledge,
            method["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans l'impact lié acceptée")
    assert knowledge.items[method["canonical_key"]]["status"] == "under_review"


def test_a_linked_review_note_enters_the_digest_when_it_is_written():
    knowledge, document = _world()
    definition = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, definition, document)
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
    _attach(knowledge, method, document)
    knowledge.add_relation(
        actor="investigation",
        from_item=method["canonical_key"],
        to_item=definition["canonical_key"],
        relation="uses",
    )
    knowledge.submit_review(definition["canonical_key"], actor="investigation")
    knowledge.submit_review(method["canonical_key"], actor="investigation")
    item = knowledge.items[definition["canonical_key"]]
    before = packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation"))
    assert "note-revue-liée" not in render_review_html(knowledge, actor="validation")
    item["review_note"] = "  "
    assert packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation")) == before
    item["review_note"] = "Note courte"
    after = packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation"))
    assert after != before
    html = render_review_html(knowledge, actor="validation")
    assert " — note-revue-liée « Note courte »" in html
    assert " — dépendance non résolue" in html
    assert after in html
    cited = render_citations(knowledge, [method["canonical_key"]], actor="response")
    assert " — note-revue-liée « Note courte »" in cited["html"]
    item["review_note"] = "Autre note"
    spanned = packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation"))
    assert spanned != after
    assert " — note-revue-liée « Autre note »" in render_review_html(knowledge, actor="validation")
    item["review_note"] = "note 2"
    try:
        render_review_html(knowledge, actor="validation")
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "chiffre" in error.cause
    else:
        raise AssertionError("note de revue liée chiffrée affichée")
    item["review_note"] = None
    assert packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation")) == before
    item["review_note"] = "Note courte"
    try:
        decide_matching_packet(
            knowledge,
            method["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans la note de revue liée acceptée")
    assert knowledge.items[method["canonical_key"]]["status"] == "under_review"


def test_linked_limits_enter_the_digest_when_they_are_set():
    knowledge, document = _world()
    definition = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, definition, document)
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
    _attach(knowledge, method, document)
    knowledge.add_relation(
        actor="investigation",
        from_item=method["canonical_key"],
        to_item=definition["canonical_key"],
        relation="uses",
    )
    knowledge.submit_review(definition["canonical_key"], actor="investigation")
    knowledge.submit_review(method["canonical_key"], actor="investigation")
    version = knowledge.versions[definition["current_version_id"]]
    before = packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation"))
    assert " — limites-liées « Hors prévision" not in render_review_html(knowledge, actor="validation")
    version["limits"] = "  "
    assert packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation")) == before
    version["limits"] = "Hors prévision"
    after = packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation"))
    assert after != before
    html = render_review_html(knowledge, actor="validation")
    assert " — limites-liées « Hors prévision. »" in html
    assert " — dépendance non résolue" in html
    assert after in html
    cited = render_citations(knowledge, [method["canonical_key"]], actor="response")
    assert " — limites-liées « Hors prévision. »" in cited["html"]
    version["limits"] = "Hors instrument"
    spanned = packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation"))
    assert spanned != after
    assert " — limites-liées « Hors instrument. »" in render_review_html(knowledge, actor="validation")
    version["limits"] = "limite 2"
    try:
        render_review_html(knowledge, actor="validation")
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "chiffre" in error.cause
    else:
        raise AssertionError("limites liées chiffrées affichées")
    version["limits"] = None
    assert packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation")) == before
    version["limits"] = "Hors prévision"
    try:
        decide_matching_packet(
            knowledge,
            method["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans les limites liées acceptée")
    assert knowledge.items[method["canonical_key"]]["status"] == "under_review"


def test_a_linked_nature_enters_the_digest_when_it_differs():
    knowledge, document = _world()
    definition = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, definition, document)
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
    _attach(knowledge, method, document)
    knowledge.add_relation(
        actor="investigation",
        from_item=method["canonical_key"],
        to_item=definition["canonical_key"],
        relation="uses",
    )
    knowledge.submit_review(definition["canonical_key"], actor="investigation")
    knowledge.submit_review(method["canonical_key"], actor="investigation")
    item = knowledge.items[definition["canonical_key"]]
    before = packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation"))
    assert "nature-liée" not in render_review_html(knowledge, actor="validation")
    item["nature"] = "connaissance_reutilisable"
    assert packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation")) == before
    item["nature"] = "observation"
    after = packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation"))
    assert after != before
    html = render_review_html(knowledge, actor="validation")
    assert " — nature-liée observation" in html
    assert " — dépendance non résolue" in html
    assert after in html
    cited = render_citations(knowledge, [method["canonical_key"]], actor="response")
    assert " — nature-liée observation" in cited["html"]
    item["nature"] = "hypothese"
    spanned = packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation"))
    assert spanned != after
    assert " — nature-liée hypothese" in render_review_html(knowledge, actor="validation")
    item["nature"] = "n2"
    try:
        render_review_html(knowledge, actor="validation")
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "chiffre" in error.cause
    else:
        raise AssertionError("nature liée chiffrée affichée")
    item["nature"] = 2
    try:
        render_review_html(knowledge, actor="validation")
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "nature" in error.cause
    else:
        raise AssertionError("nature liée illisible affichée")
    item["nature"] = "connaissance_reutilisable"
    assert packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation")) == before
    item["nature"] = "observation"
    try:
        decide_matching_packet(
            knowledge,
            method["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans la nature liée acceptée")
    assert knowledge.items[method["canonical_key"]]["status"] == "under_review"


def test_a_linked_item_type_enters_the_digest_when_it_differs():
    knowledge, document = _world()
    definition = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, definition, document)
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
    _attach(knowledge, method, document)
    knowledge.add_relation(
        actor="investigation",
        from_item=method["canonical_key"],
        to_item=definition["canonical_key"],
        relation="uses",
    )
    knowledge.submit_review(definition["canonical_key"], actor="investigation")
    knowledge.submit_review(method["canonical_key"], actor="investigation")
    item = knowledge.items[definition["canonical_key"]]
    item["item_type"] = "methode"
    before = packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation"))
    assert "type-lié" not in render_review_html(knowledge, actor="validation")
    item["item_type"] = "definition"
    after = packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation"))
    assert after != before
    html = render_review_html(knowledge, actor="validation")
    assert " — type-lié definition" in html
    assert " — dépendance non résolue" in html
    assert after in html
    cited = render_citations(knowledge, [method["canonical_key"]], actor="response")
    assert " — type-lié definition" in cited["html"]
    item["item_type"] = "formule"
    spanned = packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation"))
    assert spanned != after
    assert " — type-lié formule" in render_review_html(knowledge, actor="validation")
    item["item_type"] = "t2"
    try:
        render_review_html(knowledge, actor="validation")
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "chiffre" in error.cause
    else:
        raise AssertionError("type lié chiffré affiché")
    item["item_type"] = 2
    try:
        render_review_html(knowledge, actor="validation")
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "type" in error.cause
    else:
        raise AssertionError("type lié illisible affiché")
    item["item_type"] = "methode"
    assert packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation")) == before
    item["item_type"] = "definition"
    try:
        decide_matching_packet(
            knowledge,
            method["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans le type lié acceptée")
    assert knowledge.items[method["canonical_key"]]["status"] == "under_review"


def test_a_linked_proposer_enters_the_digest_when_it_differs():
    knowledge, document = _world()
    definition = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, definition, document)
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
    _attach(knowledge, method, document)
    knowledge.add_relation(
        actor="investigation",
        from_item=method["canonical_key"],
        to_item=definition["canonical_key"],
        relation="uses",
    )
    knowledge.submit_review(definition["canonical_key"], actor="investigation")
    knowledge.submit_review(method["canonical_key"], actor="investigation")
    version = knowledge.versions[definition["current_version_id"]]
    before = packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation"))
    assert "proposant-lié" not in render_review_html(knowledge, actor="validation")
    version["created_by"] = "investigation"
    assert packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation")) == before
    version["created_by"] = "surveillance"
    after = packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation"))
    assert after != before
    html = render_review_html(knowledge, actor="validation")
    assert " — proposant-lié surveillance" in html
    assert " — dépendance non résolue" in html
    assert after in html
    cited = render_citations(knowledge, [method["canonical_key"]], actor="response")
    assert " — proposant-lié surveillance" in cited["html"]
    version["created_by"] = "orchestrator"
    spanned = packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation"))
    assert spanned != after
    assert " — proposant-lié orchestrator" in render_review_html(knowledge, actor="validation")
    version["created_by"] = "a2"
    try:
        render_review_html(knowledge, actor="validation")
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "chiffre" in error.cause
    else:
        raise AssertionError("proposant lié chiffré affiché")
    version["created_by"] = 2
    try:
        render_review_html(knowledge, actor="validation")
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "proposant" in error.cause
    else:
        raise AssertionError("proposant lié illisible affiché")
    version["created_by"] = "investigation"
    assert packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation")) == before
    version["created_by"] = "surveillance"
    try:
        decide_matching_packet(
            knowledge,
            method["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans le proposant lié acceptée")
    assert knowledge.items[method["canonical_key"]]["status"] == "under_review"


def test_a_linked_reviewer_enters_the_digest_when_it_differs():
    knowledge, document = _world()
    definition = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, definition, document)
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
    _attach(knowledge, method, document)
    knowledge.add_relation(
        actor="investigation",
        from_item=method["canonical_key"],
        to_item=definition["canonical_key"],
        relation="uses",
    )
    knowledge.submit_review(definition["canonical_key"], actor="investigation")
    knowledge.submit_review(method["canonical_key"], actor="investigation")
    item = knowledge.items[definition["canonical_key"]]
    before = packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation"))
    assert "relecteur-lié" not in render_review_html(knowledge, actor="validation")
    item["reviewer"] = "validation"
    assert packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation")) == before
    item["reviewer"] = "surveillance"
    after = packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation"))
    assert after != before
    html = render_review_html(knowledge, actor="validation")
    assert " — relecteur-lié surveillance" in html
    assert " — dépendance non résolue" in html
    assert after in html
    cited = render_citations(knowledge, [method["canonical_key"]], actor="response")
    assert " — relecteur-lié surveillance" in cited["html"]
    item["reviewer"] = "orchestrator"
    spanned = packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation"))
    assert spanned != after
    assert " — relecteur-lié orchestrator" in render_review_html(knowledge, actor="validation")
    item["reviewer"] = "r2"
    try:
        render_review_html(knowledge, actor="validation")
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "chiffre" in error.cause
    else:
        raise AssertionError("relecteur lié chiffré affiché")
    item["reviewer"] = 2
    try:
        render_review_html(knowledge, actor="validation")
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "relecteur" in error.cause
    else:
        raise AssertionError("relecteur lié illisible affiché")
    item["reviewer"] = "validation"
    assert packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation")) == before
    item["reviewer"] = "surveillance"
    try:
        decide_matching_packet(
            knowledge,
            method["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans le relecteur lié acceptée")
    assert knowledge.items[method["canonical_key"]]["status"] == "under_review"


def test_a_linked_french_title_enters_the_digest_when_it_differs():
    knowledge, document = _world()
    definition = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, definition, document)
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
    _attach(knowledge, method, document)
    knowledge.add_relation(
        actor="investigation",
        from_item=method["canonical_key"],
        to_item=definition["canonical_key"],
        relation="uses",
    )
    knowledge.submit_review(definition["canonical_key"], actor="investigation")
    knowledge.submit_review(method["canonical_key"], actor="investigation")
    version = knowledge.versions[definition["current_version_id"]]
    version["title_fr"] = "Méthode d'élasticité"
    before = packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation"))
    assert "titre-lié" not in render_review_html(knowledge, actor="validation")
    version["title_fr"] = "Élasticité-prix de la demande"
    after = packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation"))
    assert after != before
    html = render_review_html(knowledge, actor="validation")
    assert " — titre-lié « Élasticité-prix de la demande »" in html
    assert " — dépendance non résolue" in html
    assert after in html
    cited = render_citations(knowledge, [method["canonical_key"]], actor="response")
    assert " — titre-lié « Élasticité-prix de la demande »" in cited["html"]
    version["title_fr"] = "Autre titre"
    spanned = packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation"))
    assert spanned != after
    assert " — titre-lié « Autre titre »" in render_review_html(knowledge, actor="validation")
    version["title_fr"] = "Titre 2"
    try:
        render_review_html(knowledge, actor="validation")
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "chiffre" in error.cause
    else:
        raise AssertionError("titre lié chiffré affiché")
    version["title_fr"] = 2
    try:
        _linked_title(
            knowledge,
            knowledge.items[method["canonical_key"]],
            knowledge.items[definition["canonical_key"]],
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "titre" in error.cause
    else:
        raise AssertionError("titre lié illisible affiché")
    version["title_fr"] = "Méthode d'élasticité"
    assert packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation")) == before
    version["title_fr"] = "Élasticité-prix de la demande"
    try:
        decide_matching_packet(
            knowledge,
            method["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans le titre lié acceptée")
    assert knowledge.items[method["canonical_key"]]["status"] == "under_review"


def test_a_linked_english_title_enters_the_digest_when_it_differs():
    knowledge, document = _world()
    definition = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, definition, document)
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
    _attach(knowledge, method, document)
    knowledge.add_relation(
        actor="investigation",
        from_item=method["canonical_key"],
        to_item=definition["canonical_key"],
        relation="uses",
    )
    knowledge.submit_review(definition["canonical_key"], actor="investigation")
    knowledge.submit_review(method["canonical_key"], actor="investigation")
    version = knowledge.versions[definition["current_version_id"]]
    version["title_en"] = "Elasticity method"
    before = packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation"))
    assert "titre-en-lié" not in render_review_html(knowledge, actor="validation")
    version["title_en"] = "Price elasticity of demand"
    after = packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation"))
    assert after != before
    html = render_review_html(knowledge, actor="validation")
    assert " — titre-en-lié « Price elasticity of demand »" in html
    assert " — dépendance non résolue" in html
    assert after in html
    cited = render_citations(knowledge, [method["canonical_key"]], actor="response")
    assert " — titre-en-lié « Price elasticity of demand »" in cited["html"]
    version["title_en"] = "Other English title"
    spanned = packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation"))
    assert spanned != after
    assert " — titre-en-lié « Other English title »" in render_review_html(
        knowledge, actor="validation"
    )
    version["title_en"] = "Title 2"
    try:
        render_review_html(knowledge, actor="validation")
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "chiffre" in error.cause
    else:
        raise AssertionError("titre anglais lié chiffré affiché")
    version["title_en"] = 2
    try:
        render_review_html(knowledge, actor="validation")
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "titre" in error.cause
    else:
        raise AssertionError("titre anglais lié illisible affiché")
    version["title_en"] = "Elasticity method"
    assert packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation")) == before
    version["title_en"] = "Price elasticity of demand"
    try:
        decide_matching_packet(
            knowledge,
            method["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans le titre anglais lié acceptée")
    assert knowledge.items[method["canonical_key"]]["status"] == "under_review"


def test_a_linked_statement_enters_the_digest_when_it_differs():
    knowledge, document = _world()
    definition = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, definition, document)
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
    _attach(knowledge, method, document)
    knowledge.add_relation(
        actor="investigation",
        from_item=method["canonical_key"],
        to_item=definition["canonical_key"],
        relation="uses",
    )
    knowledge.submit_review(definition["canonical_key"], actor="investigation")
    knowledge.submit_review(method["canonical_key"], actor="investigation")
    version = knowledge.versions[definition["current_version_id"]]
    version["statement"] = "Estimer l'élasticité-prix à partir de la définition."
    before = packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation"))
    assert "énoncé-lié" not in render_review_html(knowledge, actor="validation")
    version["statement"] = (
        "Rapport de la variation relative de la quantité demandée à la variation relative du prix."
    )
    after = packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation"))
    assert after != before
    html = render_review_html(knowledge, actor="validation")
    assert (
        " — énoncé-lié « Rapport de la variation relative de la quantité demandée "
        "à la variation relative du prix. »"
    ) in html
    assert " — dépendance non résolue" in html
    assert after in html
    cited = render_citations(knowledge, [method["canonical_key"]], actor="response")
    assert " — énoncé-lié « Rapport de la variation relative" in cited["html"]
    version["statement"] = "Périmètre 2026"
    spanned = packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation"))
    assert spanned != after
    assert " — énoncé-lié « Périmètre 2026 »" in render_review_html(knowledge, actor="validation")
    version["statement"] = 2
    try:
        _linked_statement(
            knowledge,
            knowledge.items[method["canonical_key"]],
            knowledge.items[definition["canonical_key"]],
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "énoncé" in error.cause
    else:
        raise AssertionError("énoncé lié illisible affiché")
    version["statement"] = "Estimer l'élasticité-prix à partir de la définition."
    assert packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation")) == before
    version["statement"] = (
        "Rapport de la variation relative de la quantité demandée à la variation relative du prix."
    )
    try:
        decide_matching_packet(
            knowledge,
            method["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans l'énoncé lié acceptée")
    assert knowledge.items[method["canonical_key"]]["status"] == "under_review"


def test_a_linked_alias_enters_the_digest_when_it_is_set():
    knowledge, document = _world()
    definition = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, definition, document)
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
    _attach(knowledge, method, document)
    knowledge.add_relation(
        actor="investigation",
        from_item=method["canonical_key"],
        to_item=definition["canonical_key"],
        relation="uses",
    )
    knowledge.submit_review(definition["canonical_key"], actor="investigation")
    knowledge.submit_review(method["canonical_key"], actor="investigation")
    item = knowledge.items[definition["canonical_key"]]
    before = packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation"))
    html = render_review_html(knowledge, actor="validation")
    assert (
        " — alias-lié en traduction « Price elasticity of demand » ; "
        "fr canonique « Élasticité-prix de la demande »"
    ) in html
    item["aliases"] = {}
    cleared = packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation"))
    assert cleared != before
    assert "linked_aliases" not in review_packet(
        knowledge, method["canonical_key"], actor="validation"
    )["relations"][0]
    item["aliases"] = {"fr": [{"alias": "élasticité", "kind": "traduction"}]}
    after = packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation"))
    assert after != before
    html = render_review_html(knowledge, actor="validation")
    assert " — alias-lié fr traduction « élasticité »" in html
    assert " — dépendance non résolue" in html
    assert after in html
    cited = render_citations(knowledge, [method["canonical_key"]], actor="response")
    assert " — alias-lié fr traduction « élasticité »" in cited["html"]
    item["aliases"] = {
        "fr": [{"alias": "élasticité", "kind": "traduction"}],
        "en": [{"alias": "elasticity", "kind": "traduction"}],
    }
    spanned = packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation"))
    assert spanned != after
    assert " — alias-lié en traduction « elasticity » ; fr traduction « élasticité »" in render_review_html(
        knowledge, actor="validation"
    )
    item["aliases"] = {"fr": [{"alias": "taux 2", "kind": "traduction"}]}
    try:
        render_review_html(knowledge, actor="validation")
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "chiffre" in error.cause
    else:
        raise AssertionError("alias lié chiffré affiché")
    item["aliases"] = "oui"
    try:
        _linked_aliases(item)
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "alias" in error.cause
    else:
        raise AssertionError("alias lié illisible affiché")
    item["aliases"] = {}
    assert packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation")) == cleared
    item["aliases"] = {"fr": [{"alias": "élasticité", "kind": "traduction"}]}
    try:
        decide_matching_packet(
            knowledge,
            method["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans l'alias lié acceptée")
    assert knowledge.items[method["canonical_key"]]["status"] == "under_review"


def test_a_linked_created_at_enters_the_digest_when_it_is_set():
    knowledge, document = _world()
    definition = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, definition, document)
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
    _attach(knowledge, method, document)
    knowledge.add_relation(
        actor="investigation",
        from_item=method["canonical_key"],
        to_item=definition["canonical_key"],
        relation="uses",
    )
    knowledge.submit_review(definition["canonical_key"], actor="investigation")
    knowledge.submit_review(method["canonical_key"], actor="investigation")
    version = knowledge.versions[definition["current_version_id"]]
    before = packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation"))
    html = render_review_html(knowledge, actor="validation")
    assert " — écriture-liée 2026-11-17T22:00:00+0100" in html
    assert "2026-11-17T21:00:00Z" not in html
    assert " — dépendance non résolue" in html
    cited = render_citations(knowledge, [method["canonical_key"]], actor="response")
    assert " — écriture-liée 2026-11-17T22:00:00+0100" in cited["html"]
    version["created_at"] = "2026-11-17T20:00:00Z"
    after = packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation"))
    assert after != before
    moved = render_review_html(knowledge, actor="validation")
    assert " — écriture-liée 2026-11-17T21:00:00+0100" in moved
    assert "2026-11-17T20:00:00Z" not in moved
    assert after in moved
    version["created_at"] = None
    cleared = packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation"))
    assert cleared != after
    assert "linked_created_at" not in review_packet(
        knowledge, method["canonical_key"], actor="validation"
    )["relations"][0]
    version["created_at"] = 2
    try:
        _linked_created_at(knowledge, knowledge.items[definition["canonical_key"]])
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "écriture" in error.cause
    else:
        raise AssertionError("écriture liée illisible affichée")
    version["created_at"] = "2.1%"
    try:
        _linked_created_at(knowledge, knowledge.items[definition["canonical_key"]])
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "écriture" in error.cause
    else:
        raise AssertionError("écriture liée chiffrée affichée")
    version["created_at"] = None
    assert packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation")) == cleared
    version["created_at"] = "2026-11-17T20:00:00Z"
    try:
        decide_matching_packet(
            knowledge,
            method["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans l'écriture liée acceptée")
    assert knowledge.items[method["canonical_key"]]["status"] == "under_review"


def test_a_linked_declared_method_enters_the_digest_when_it_is_set():
    knowledge, document = _world()
    definition = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, definition, document)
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
    _attach(knowledge, method, document)
    knowledge.add_relation(
        actor="investigation",
        from_item=method["canonical_key"],
        to_item=definition["canonical_key"],
        relation="uses",
    )
    knowledge.submit_review(definition["canonical_key"], actor="investigation")
    knowledge.submit_review(method["canonical_key"], actor="investigation")
    version = knowledge.versions[method["current_version_id"]]
    before = packet_digest(review_packet(knowledge, definition["canonical_key"], actor="validation"))
    assert "méthode-liée" not in render_review_html(knowledge, actor="validation")
    version["type_payload"] = {"method_id": "aqe.placeholder.identity", "method_version": "0.1"}
    after = packet_digest(review_packet(knowledge, definition["canonical_key"], actor="validation"))
    assert after != before
    html = render_review_html(knowledge, actor="validation")
    assert " — méthode-liée aqe.placeholder.identity 0.1" in html
    assert after in html
    cited = render_citations(knowledge, [definition["canonical_key"]], actor="response")
    assert " — méthode-liée aqe.placeholder.identity 0.1" in cited["html"]
    version["type_payload"] = {"method_id": "aqe.placeholder.identity", "method_version": "0.2"}
    spanned = packet_digest(review_packet(knowledge, definition["canonical_key"], actor="validation"))
    assert spanned != after
    assert " — méthode-liée aqe.placeholder.identity 0.2" in render_review_html(
        knowledge, actor="validation"
    )
    version["type_payload"] = {}
    assert packet_digest(review_packet(knowledge, definition["canonical_key"], actor="validation")) == before
    version["type_payload"] = "oui"
    try:
        _linked_declared_method(knowledge, knowledge.items[method["canonical_key"]])
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "méthode" in error.cause
    else:
        raise AssertionError("méthode liée illisible affichée")
    version["type_payload"] = {"method_id": 2}
    try:
        _linked_declared_method(knowledge, knowledge.items[method["canonical_key"]])
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "méthode" in error.cause
    else:
        raise AssertionError("identifiant de méthode lié illisible affiché")
    version["type_payload"] = {}
    assert packet_digest(review_packet(knowledge, definition["canonical_key"], actor="validation")) == before
    version["type_payload"] = {"method_id": "aqe.placeholder.identity", "method_version": "0.1"}
    try:
        decide_matching_packet(
            knowledge,
            definition["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans la méthode liée acceptée")
    assert knowledge.items[definition["canonical_key"]]["status"] == "under_review"


def test_a_linked_source_gate_enters_the_digest():
    knowledge, document = _world()
    definition = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, definition, document)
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
    _attach(knowledge, method, document)
    knowledge.add_relation(
        actor="investigation",
        from_item=method["canonical_key"],
        to_item=definition["canonical_key"],
        relation="uses",
    )
    knowledge.submit_review(definition["canonical_key"], actor="investigation")
    knowledge.submit_review(method["canonical_key"], actor="investigation")
    proof = next(
        row
        for row in knowledge.evidence.values()
        if row["version_id"] == definition["current_version_id"]
    )
    before = packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation"))
    html = render_review_html(knowledge, actor="validation")
    assert " — seuil-lié crossref atteint" in html
    assert " — dépendance non résolue" in html
    assert before in html
    cited = render_citations(knowledge, [method["canonical_key"]], actor="response")
    assert " — seuil-lié crossref atteint" in cited["html"]
    proof["source_id"] = "autre"
    after = packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation"))
    assert after != before
    assert " — seuil-lié autre atteint" in render_review_html(knowledge, actor="validation")
    proof["source_id"] = "src2"
    spanned = packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation"))
    assert spanned != after
    assert " — seuil-lié src2 atteint" in render_review_html(knowledge, actor="validation")
    proof["role"] = "contredit"
    cleared = packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation"))
    assert cleared != spanned
    assert " — seuil-lié aucune non atteint" in render_review_html(knowledge, actor="validation")
    try:
        _linked_source_gate_line({"linked_source_gate": "oui"})
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "seuil" in error.cause
    else:
        raise AssertionError("seuil lié illisible affiché")
    try:
        _linked_source_gate_line({"linked_source_gate": {"sources": [2], "kc06_ready": True}})
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "seuil" in error.cause
    else:
        raise AssertionError("source liée illisible affichée")
    proof["source_id"] = "crossref"
    proof["role"] = "definition"
    assert packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation")) == before
    proof["source_id"] = "autre"
    try:
        decide_matching_packet(
            knowledge,
            method["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans le seuil lié acceptée")
    assert knowledge.items[method["canonical_key"]]["status"] == "under_review"


def test_a_linked_declared_case_enters_the_digest_when_it_is_set():
    knowledge, document = _world()
    definition = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, definition, document)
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
    _attach(knowledge, method, document)
    knowledge.add_relation(
        actor="investigation",
        from_item=method["canonical_key"],
        to_item=definition["canonical_key"],
        relation="uses",
    )
    knowledge.submit_review(definition["canonical_key"], actor="investigation")
    knowledge.submit_review(method["canonical_key"], actor="investigation")
    version = knowledge.versions[method["current_version_id"]]
    before = packet_digest(review_packet(knowledge, definition["canonical_key"], actor="validation"))
    assert "cas-liés" not in render_review_html(knowledge, actor="validation")
    version["type_payload"] = {"golden_tests": [{"path": "aqe/tests/golden/elasticite.json"}]}
    after = packet_digest(review_packet(knowledge, definition["canonical_key"], actor="validation"))
    assert after != before
    html = render_review_html(knowledge, actor="validation")
    assert " — cas-liés aqe/tests/golden/elasticite.json" in html
    assert after in html
    cited = render_citations(knowledge, [definition["canonical_key"]], actor="response")
    assert " — cas-liés aqe/tests/golden/elasticite.json" in cited["html"]
    version["type_payload"] = {
        "golden_tests": [
            {"path": "aqe/tests/golden/elasticite.json"},
            {"path": "aqe/tests/golden/v2.json"},
        ]
    }
    spanned = packet_digest(review_packet(knowledge, definition["canonical_key"], actor="validation"))
    assert spanned != after
    assert " — cas-liés aqe/tests/golden/elasticite.json ; aqe/tests/golden/v2.json" in render_review_html(
        knowledge, actor="validation"
    )
    version["type_payload"] = {"golden_tests": []}
    assert packet_digest(review_packet(knowledge, definition["canonical_key"], actor="validation")) == before
    version["type_payload"] = {"golden_tests": "oui"}
    try:
        _linked_declared_cases(knowledge, knowledge.items[method["canonical_key"]])
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "cas" in error.cause
    else:
        raise AssertionError("cas lié illisible affiché")
    version["type_payload"] = {"golden_tests": [{"path": 2}]}
    try:
        _linked_declared_cases(knowledge, knowledge.items[method["canonical_key"]])
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "cas" in error.cause
    else:
        raise AssertionError("chemin de cas lié illisible affiché")
    version["type_payload"] = {"golden_tests": []}
    assert packet_digest(review_packet(knowledge, definition["canonical_key"], actor="validation")) == before
    version["type_payload"] = {"golden_tests": [{"path": "aqe/tests/golden/elasticite.json"}]}
    try:
        decide_matching_packet(
            knowledge,
            definition["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans le cas lié acceptée")
    assert knowledge.items[definition["canonical_key"]]["status"] == "under_review"


def test_a_linked_control_enters_the_digest_when_it_is_set():
    knowledge, document = _world()
    definition = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, definition, document)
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
    _attach(knowledge, method, document)
    knowledge.add_relation(
        actor="investigation",
        from_item=method["canonical_key"],
        to_item=definition["canonical_key"],
        relation="uses",
    )
    knowledge.submit_review(definition["canonical_key"], actor="investigation")
    knowledge.submit_review(method["canonical_key"], actor="investigation")
    version = knowledge.versions[method["current_version_id"]]
    first_hash = "ab" * 32
    second_hash = "cd" * 32
    before = packet_digest(review_packet(knowledge, definition["canonical_key"], actor="validation"))
    assert "contrôle-lié" not in render_review_html(knowledge, actor="validation")
    version["type_payload"] = {
        "golden_tests": [{"path": "aqe/tests/golden/elasticite.json", "hash": first_hash}]
    }
    after = packet_digest(review_packet(knowledge, definition["canonical_key"], actor="validation"))
    assert after != before
    html = render_review_html(knowledge, actor="validation")
    assert f" — contrôle-lié cas de référence aqe/tests/golden/elasticite.json {first_hash}" in html
    assert after in html
    cited = render_citations(knowledge, [definition["canonical_key"]], actor="response")
    assert f" — contrôle-lié cas de référence aqe/tests/golden/elasticite.json {first_hash}" in cited["html"]
    version["type_payload"] = {
        "golden_tests": [{"path": "aqe/tests/golden/elasticite.json", "hash": second_hash}]
    }
    moved = packet_digest(review_packet(knowledge, definition["canonical_key"], actor="validation"))
    assert moved != after
    version["type_payload"] = {
        "golden_tests": [{"path": "aqe/tests/golden/elasticite.json", "hash": second_hash}],
        "differential": {"path": "sd/controle.json", "hash": first_hash},
    }
    spanned = packet_digest(review_packet(knowledge, definition["canonical_key"], actor="validation"))
    assert spanned != moved
    assert (
        " — contrôle-lié cas de référence aqe/tests/golden/elasticite.json "
        f"{second_hash} ; contrôle différentiel sd/controle.json {first_hash}"
    ) in render_review_html(knowledge, actor="validation")
    version["type_payload"] = {}
    assert packet_digest(review_packet(knowledge, definition["canonical_key"], actor="validation")) == before
    version["type_payload"] = {"golden_tests": [{"path": "aqe/tests/golden/elasticite.json", "hash": 2}]}
    try:
        _linked_controls(knowledge, knowledge.items[method["canonical_key"]])
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "contrôle" in error.cause
    else:
        raise AssertionError("contrôle lié illisible affiché")
    version["type_payload"] = {"differential": "oui"}
    try:
        _linked_controls(knowledge, knowledge.items[method["canonical_key"]])
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "contrôle" in error.cause
    else:
        raise AssertionError("contrôle différentiel lié illisible affiché")
    version["type_payload"] = {}
    assert packet_digest(review_packet(knowledge, definition["canonical_key"], actor="validation")) == before
    version["type_payload"] = {
        "golden_tests": [{"path": "aqe/tests/golden/elasticite.json", "hash": first_hash}]
    }
    try:
        decide_matching_packet(
            knowledge,
            definition["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans le contrôle lié acceptée")
    assert knowledge.items[definition["canonical_key"]]["status"] == "under_review"


def test_a_linked_checklist_enters_the_digest_when_a_box_is_ticked():
    knowledge, document = _world()
    definition = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, definition, document)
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
    _attach(knowledge, method, document)
    knowledge.add_relation(
        actor="investigation",
        from_item=method["canonical_key"],
        to_item=definition["canonical_key"],
        relation="uses",
    )
    knowledge.submit_review(definition["canonical_key"], actor="investigation")
    knowledge.submit_review(method["canonical_key"], actor="investigation")
    item = knowledge.items[definition["canonical_key"]]
    before = packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation"))
    assert "liste-liée" not in render_review_html(knowledge, actor="validation")
    blank = {key: False for key in CHECKLIST_KEYS}
    knowledge.reviews["revue-liee"] = {"checklist": dict(blank)}
    item["current_review_id"] = "revue-liee"
    assert packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation")) == before
    ticked = dict(blank)
    ticked["provenance"] = True
    knowledge.reviews["revue-liee"]["checklist"] = ticked
    after = packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation"))
    assert after != before
    html = render_review_html(knowledge, actor="validation")
    assert " — liste-liée Provenance identifiable" in html
    assert " — dépendance non résolue" in html
    assert after in html
    cited = render_citations(knowledge, [method["canonical_key"]], actor="response")
    assert " — liste-liée Provenance identifiable" in cited["html"]
    ticked["coherence"] = True
    spanned = packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation"))
    assert spanned != after
    assert " — liste-liée Provenance identifiable ; Cohérence logique" in render_review_html(
        knowledge, actor="validation"
    )
    knowledge.reviews["revue-liee"]["checklist"] = dict(blank)
    assert packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation")) == before
    knowledge.reviews["revue-liee"]["checklist"] = "oui"
    try:
        _linked_checklist(knowledge, item)
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "liste" in error.cause
    else:
        raise AssertionError("liste liée illisible affichée")
    broken = dict(blank)
    broken["provenance"] = "oui"
    knowledge.reviews["revue-liee"]["checklist"] = broken
    try:
        _linked_checklist(knowledge, item)
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "liste" in error.cause
    else:
        raise AssertionError("case liée illisible affichée")
    try:
        _linked_checklist_line({"linked_checklist": ["date 2"]}, "un chiffre est entré dans l'écran de revue")
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "liste" in error.cause
    else:
        raise AssertionError("case liée inconnue affichée")
    knowledge.reviews["revue-liee"]["checklist"] = dict(blank)
    assert packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation")) == before
    knowledge.reviews["revue-liee"]["checklist"] = ticked
    try:
        decide_matching_packet(
            knowledge,
            method["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans la liste liée acceptée")
    assert knowledge.items[method["canonical_key"]]["status"] == "under_review"


def test_a_linked_divergence_enters_the_digest_when_it_is_set():
    knowledge, document = _world()
    definition = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, definition, document)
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
    _attach(knowledge, method, document)
    knowledge.add_relation(
        actor="investigation",
        from_item=method["canonical_key"],
        to_item=definition["canonical_key"],
        relation="uses",
    )
    knowledge.submit_review(definition["canonical_key"], actor="investigation")
    knowledge.submit_review(method["canonical_key"], actor="investigation")
    item = knowledge.items[definition["canonical_key"]]
    before = packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation"))
    assert "divergence-liée" not in render_review_html(knowledge, actor="validation")
    item["divergences"] = []
    assert packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation")) == before
    item["divergences"] = [
        {
            "divergence_id": "div-0007",
            "relation_id": "rel-b",
            "from_id": "doc-a",
            "to_id": "doc-b",
        }
    ]
    after = packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation"))
    assert after != before
    html = render_review_html(knowledge, actor="validation")
    assert " — divergence-liée relation rel-b de doc-a vers doc-b" in html
    assert "div-0007" not in html
    assert " — dépendance non résolue" in html
    assert after in html
    cited = render_citations(knowledge, [method["canonical_key"]], actor="response")
    assert " — divergence-liée relation rel-b de doc-a vers doc-b" in cited["html"]
    assert "div-0007" not in cited["html"]
    item["divergences"] = [
        {
            "divergence_id": "div-0008",
            "relation_id": "rel-b",
            "from_id": "doc-a",
            "to_id": "doc-b",
        }
    ]
    moved = packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation"))
    assert moved != after
    assert "div-0008" not in render_review_html(knowledge, actor="validation")
    item["divergences"] = [
        {
            "divergence_id": "div-0008",
            "relation_id": "rel-b",
            "from_id": "doc-a",
            "to_id": "doc-b",
        },
        {
            "divergence_id": "div-0001",
            "relation_id": "rel-a",
            "from_id": "doc-c",
            "to_id": "doc-d",
        },
    ]
    spanned = packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation"))
    assert spanned != moved
    assert (
        " — divergence-liée relation rel-a de doc-c vers doc-d ; "
        "relation rel-b de doc-a vers doc-b"
    ) in render_review_html(knowledge, actor="validation")
    item["divergences"] = []
    assert packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation")) == before
    item["divergences"] = "oui"
    try:
        _linked_divergences(item)
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "divergence" in error.cause
    else:
        raise AssertionError("divergence liée illisible affichée")
    item["divergences"] = [{"relation_id": 2, "from_id": "doc-a", "to_id": "doc-b"}]
    try:
        _linked_divergences(item)
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "divergence" in error.cause
    else:
        raise AssertionError("identifiant de divergence lié illisible affiché")
    item["divergences"] = []
    assert packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation")) == before
    item["divergences"] = [
        {
            "divergence_id": "div-0007",
            "relation_id": "rel-b",
            "from_id": "doc-a",
            "to_id": "doc-b",
        }
    ]
    try:
        decide_matching_packet(
            knowledge,
            method["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans la divergence liée acceptée")
    assert knowledge.items[method["canonical_key"]]["status"] == "under_review"


def test_a_linked_source_update_enters_the_digest_when_it_is_set():
    knowledge, document = _world()
    definition = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, definition, document)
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
    _attach(knowledge, method, document)
    knowledge.add_relation(
        actor="investigation",
        from_item=method["canonical_key"],
        to_item=definition["canonical_key"],
        relation="uses",
    )
    knowledge.submit_review(definition["canonical_key"], actor="investigation")
    knowledge.submit_review(method["canonical_key"], actor="investigation")
    item = knowledge.items[definition["canonical_key"]]
    before = packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation"))
    assert "source-liée" not in render_review_html(knowledge, actor="validation")
    item["source_updated"] = {}
    assert packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation")) == before
    item["source_updated"] = {
        "document_id": "doc-secret",
        "evidence_version": "ver-cited",
        "current_version": "ver-current",
    }
    after = packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation"))
    assert after != before
    html = render_review_html(knowledge, actor="validation")
    assert " — source-liée version citée ver-cited, version courante ver-current" in html
    assert "doc-secret" not in html
    assert " — dépendance non résolue" in html
    assert after in html
    cited = render_citations(knowledge, [method["canonical_key"]], actor="response")
    assert " — source-liée version citée ver-cited, version courante ver-current" in cited["html"]
    assert "doc-secret" not in cited["html"]
    item["source_updated"] = {
        "document_id": "doc-secret",
        "evidence_version": "ver-cited",
        "current_version": "v2",
    }
    moved = packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation"))
    assert moved != after
    assert " — source-liée version citée ver-cited, version courante v2" in render_review_html(
        knowledge, actor="validation"
    )
    item["source_updated"] = {}
    assert packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation")) == before
    item["source_updated"] = "oui"
    try:
        _linked_source_update(item)
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "source" in error.cause
    else:
        raise AssertionError("source liée illisible affichée")
    item["source_updated"] = {"evidence_version": 2, "current_version": "ver-current"}
    try:
        _linked_source_update(item)
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "source" in error.cause
    else:
        raise AssertionError("version de source liée illisible affichée")
    item["source_updated"] = {}
    assert packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation")) == before
    item["source_updated"] = {
        "document_id": "doc-secret",
        "evidence_version": "ver-cited",
        "current_version": "ver-current",
    }
    try:
        decide_matching_packet(
            knowledge,
            method["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans la source liée acceptée")
    assert knowledge.items[method["canonical_key"]]["status"] == "under_review"


def test_a_linked_contest_reason_enters_the_digest_when_it_is_set():
    knowledge, document = _world()
    definition = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, definition, document)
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
    _attach(knowledge, method, document)
    knowledge.add_relation(
        actor="investigation",
        from_item=method["canonical_key"],
        to_item=definition["canonical_key"],
        relation="uses",
    )
    knowledge.submit_review(definition["canonical_key"], actor="investigation")
    knowledge.submit_review(method["canonical_key"], actor="investigation")
    item = knowledge.items[definition["canonical_key"]]
    before = packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation"))
    assert "contestation-liée" not in render_review_html(knowledge, actor="validation")
    item["contest_reason"] = "   "
    assert packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation")) == before
    item["contest_reason"] = "Les deux lectures divergent"
    after = packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation"))
    assert after != before
    html = render_review_html(knowledge, actor="validation")
    assert " — contestation-liée « Les deux lectures divergent. »" in html
    assert " — dépendance non résolue" in html
    assert after in html
    cited = render_citations(knowledge, [method["canonical_key"]], actor="response")
    assert " — contestation-liée « Les deux lectures divergent. »" in cited["html"]
    item["contest_reason"] = "Les deux lectures divergent vraiment."
    spanned = packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation"))
    assert spanned != after
    assert " — contestation-liée « Les deux lectures divergent vraiment. »" in render_review_html(
        knowledge, actor="validation"
    )
    item["contest_reason"] = "taux 2"
    try:
        render_review_html(knowledge, actor="validation")
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "chiffre" in error.cause
    else:
        raise AssertionError("contestation liée chiffrée affichée")
    item["contest_reason"] = 2
    try:
        _linked_contest_reason(item)
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "contestation" in error.cause
    else:
        raise AssertionError("contestation liée illisible affichée")
    item["contest_reason"] = None
    assert packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation")) == before
    item["contest_reason"] = "Les deux lectures divergent"
    try:
        decide_matching_packet(
            knowledge,
            method["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans la contestation liée acceptée")
    assert knowledge.items[method["canonical_key"]]["status"] == "under_review"


def test_a_linked_deprecation_reason_enters_the_digest_when_it_is_set():
    knowledge, document = _world()
    definition = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, definition, document)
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
    _attach(knowledge, method, document)
    knowledge.add_relation(
        actor="investigation",
        from_item=method["canonical_key"],
        to_item=definition["canonical_key"],
        relation="uses",
    )
    knowledge.submit_review(definition["canonical_key"], actor="investigation")
    knowledge.submit_review(method["canonical_key"], actor="investigation")
    item = knowledge.items[definition["canonical_key"]]
    before = packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation"))
    assert "dépréciation-liée" not in render_review_html(knowledge, actor="validation")
    item["deprecation_reason"] = "   "
    assert packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation")) == before
    item["deprecation_reason"] = "La fiche est trop large"
    after = packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation"))
    assert after != before
    html = render_review_html(knowledge, actor="validation")
    assert " — dépréciation-liée « La fiche est trop large. »" in html
    assert " — dépendance non résolue" in html
    assert after in html
    cited = render_citations(knowledge, [method["canonical_key"]], actor="response")
    assert " — dépréciation-liée « La fiche est trop large. »" in cited["html"]
    item["deprecation_reason"] = "La fiche est trop large pour ce périmètre."
    spanned = packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation"))
    assert spanned != after
    assert " — dépréciation-liée « La fiche est trop large pour ce périmètre. »" in render_review_html(
        knowledge, actor="validation"
    )
    item["deprecation_reason"] = "taux 2"
    try:
        render_review_html(knowledge, actor="validation")
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "chiffre" in error.cause
    else:
        raise AssertionError("dépréciation liée chiffrée affichée")
    item["deprecation_reason"] = 2
    try:
        _linked_deprecation_reason(item)
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "dépréciation" in error.cause
    else:
        raise AssertionError("dépréciation liée illisible affichée")
    item["deprecation_reason"] = None
    assert packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation")) == before
    item["deprecation_reason"] = "La fiche est trop large"
    try:
        decide_matching_packet(
            knowledge,
            method["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans la dépréciation liée acceptée")
    assert knowledge.items[method["canonical_key"]]["status"] == "under_review"


def test_a_linked_replacement_enters_the_digest_when_it_is_set():
    knowledge, document = _world()
    definition = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, definition, document)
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
    _attach(knowledge, method, document)
    knowledge.add_relation(
        actor="investigation",
        from_item=method["canonical_key"],
        to_item=definition["canonical_key"],
        relation="uses",
    )
    knowledge.submit_review(definition["canonical_key"], actor="investigation")
    knowledge.submit_review(method["canonical_key"], actor="investigation")
    item = knowledge.items[definition["canonical_key"]]
    before = packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation"))
    assert "remplaçant-lié" not in render_review_html(knowledge, actor="validation")
    item["replacement"] = "   "
    assert packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation")) == before
    item["replacement"] = "ck.demand.other"
    after = packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation"))
    assert after != before
    html = render_review_html(knowledge, actor="validation")
    assert " — remplaçant-lié ck.demand.other" in html
    assert " — dépendance non résolue" in html
    assert after in html
    cited = render_citations(knowledge, [method["canonical_key"]], actor="response")
    assert " — remplaçant-lié ck.demand.other" in cited["html"]
    item["replacement"] = "ck.demand.other_v2"
    spanned = packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation"))
    assert spanned != after
    assert _linked_replacement_line({"linked_replacement": "ck.demand.other_v2"}) == (
        " — remplaçant-lié ck.demand.other_v2"
    )
    item["replacement"] = None
    assert packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation")) == before
    item["replacement"] = 2
    try:
        _linked_replacement(item)
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "remplaçant" in error.cause
    else:
        raise AssertionError("remplaçant lié illisible affiché")
    item["replacement"] = None
    assert packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation")) == before
    item["replacement"] = "ck.demand.other"
    try:
        decide_matching_packet(
            knowledge,
            method["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans le remplaçant lié acceptée")
    assert knowledge.items[method["canonical_key"]]["status"] == "under_review"


def test_a_linked_dissent_enters_the_digest_when_it_is_set():
    knowledge, document = _world()
    definition = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, definition, document)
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
    _attach(knowledge, method, document)
    knowledge.add_relation(
        actor="investigation",
        from_item=method["canonical_key"],
        to_item=definition["canonical_key"],
        relation="uses",
    )
    knowledge.submit_review(definition["canonical_key"], actor="investigation")
    knowledge.submit_review(method["canonical_key"], actor="investigation")
    item = knowledge.items[definition["canonical_key"]]
    before = packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation"))
    assert "avis-lié" not in render_review_html(knowledge, actor="validation")
    knowledge.reviews["revue-avis"] = {"dissent": "   "}
    item["current_review_id"] = "revue-avis"
    assert packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation")) == before
    knowledge.reviews["revue-avis"]["dissent"] = "Lecture contraire retenue"
    after = packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation"))
    assert after != before
    html = render_review_html(knowledge, actor="validation")
    assert " — avis-lié « Lecture contraire retenue. »" in html
    assert " — dépendance non résolue" in html
    assert after in html
    cited = render_citations(knowledge, [method["canonical_key"]], actor="response")
    assert " — avis-lié « Lecture contraire retenue. »" in cited["html"]
    knowledge.reviews["revue-avis"]["dissent"] = "Lecture contraire retenue vraiment."
    spanned = packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation"))
    assert spanned != after
    assert " — avis-lié « Lecture contraire retenue vraiment. »" in render_review_html(
        knowledge, actor="validation"
    )
    knowledge.reviews["revue-avis"]["dissent"] = "taux 2"
    try:
        render_review_html(knowledge, actor="validation")
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "chiffre" in error.cause
    else:
        raise AssertionError("avis lié chiffré affiché")
    knowledge.reviews["revue-avis"]["dissent"] = 2
    try:
        _linked_dissent(knowledge, item)
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "avis" in error.cause
    else:
        raise AssertionError("avis lié illisible affiché")
    knowledge.reviews["revue-avis"]["dissent"] = None
    assert packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation")) == before
    knowledge.reviews["revue-avis"]["dissent"] = "Lecture contraire retenue"
    try:
        decide_matching_packet(
            knowledge,
            method["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans l'avis lié acceptée")
    assert knowledge.items[method["canonical_key"]]["status"] == "under_review"


def test_a_linked_decided_at_enters_the_digest_when_it_is_set():
    knowledge, document = _world()
    definition = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, definition, document)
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
    _attach(knowledge, method, document)
    knowledge.add_relation(
        actor="investigation",
        from_item=method["canonical_key"],
        to_item=definition["canonical_key"],
        relation="uses",
    )
    knowledge.submit_review(definition["canonical_key"], actor="investigation")
    knowledge.submit_review(method["canonical_key"], actor="investigation")
    item = knowledge.items[definition["canonical_key"]]
    before = packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation"))
    assert "décision-liée" not in render_review_html(knowledge, actor="validation")
    knowledge.reviews["revue-decision"] = {"decided_at": "   "}
    item["current_review_id"] = "revue-decision"
    assert packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation")) == before
    knowledge.reviews["revue-decision"]["decided_at"] = "2026-11-17T21:00:00Z"
    after = packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation"))
    assert after != before
    html = render_review_html(knowledge, actor="validation")
    assert " — décision-liée 2026-11-17T22:00:00+0100" in html
    assert "2026-11-17T21:00:00Z" not in html
    assert " — dépendance non résolue" in html
    assert after in html
    cited = render_citations(knowledge, [method["canonical_key"]], actor="response")
    assert " — décision-liée 2026-11-17T22:00:00+0100" in cited["html"]
    knowledge.reviews["revue-decision"]["decided_at"] = "2026-11-17T20:00:00Z"
    moved = packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation"))
    assert moved != after
    shown = render_review_html(knowledge, actor="validation")
    assert " — décision-liée 2026-11-17T21:00:00+0100" in shown
    assert "2026-11-17T20:00:00Z" not in shown
    knowledge.reviews["revue-decision"]["decided_at"] = None
    assert packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation")) == before
    knowledge.reviews["revue-decision"]["decided_at"] = 2
    try:
        _linked_decided_at(knowledge, item)
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "décision" in error.cause
    else:
        raise AssertionError("décision liée illisible affichée")
    knowledge.reviews["revue-decision"]["decided_at"] = "2.1%"
    try:
        _linked_decided_at(knowledge, item)
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "décision" in error.cause
    else:
        raise AssertionError("décision liée chiffrée affichée")
    knowledge.reviews["revue-decision"]["decided_at"] = None
    assert packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation")) == before
    knowledge.reviews["revue-decision"]["decided_at"] = "2026-11-17T21:00:00Z"
    try:
        decide_matching_packet(
            knowledge,
            method["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans la décision liée acceptée")
    assert knowledge.items[method["canonical_key"]]["status"] == "under_review"


def test_a_linked_decision_enters_the_digest_when_it_is_set():
    knowledge, document = _world()
    definition = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, definition, document)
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
    _attach(knowledge, method, document)
    knowledge.add_relation(
        actor="investigation",
        from_item=method["canonical_key"],
        to_item=definition["canonical_key"],
        relation="uses",
    )
    knowledge.submit_review(definition["canonical_key"], actor="investigation")
    knowledge.submit_review(method["canonical_key"], actor="investigation")
    item = knowledge.items[definition["canonical_key"]]
    before = packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation"))
    assert "choix-lié" not in render_review_html(knowledge, actor="validation")
    knowledge.reviews["revue-choix"] = {"decision": "   "}
    item["current_review_id"] = "revue-choix"
    assert packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation")) == before
    knowledge.reviews["revue-choix"]["decision"] = "complements"
    after = packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation"))
    assert after != before
    html = render_review_html(knowledge, actor="validation")
    assert " — choix-lié complements" in html
    assert " — dépendance non résolue" in html
    assert after in html
    cited = render_citations(knowledge, [method["canonical_key"]], actor="response")
    assert " — choix-lié complements" in cited["html"]
    knowledge.reviews["revue-choix"]["decision"] = "rejeter"
    spanned = packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation"))
    assert spanned != after
    assert " — choix-lié rejeter" in render_review_html(knowledge, actor="validation")
    knowledge.reviews["revue-choix"]["decision"] = "choix 2"
    try:
        render_review_html(knowledge, actor="validation")
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "chiffre" in error.cause
    else:
        raise AssertionError("choix lié chiffré affiché")
    knowledge.reviews["revue-choix"]["decision"] = 2
    try:
        _linked_decision(knowledge, item)
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "choix" in error.cause
    else:
        raise AssertionError("choix lié illisible affiché")
    knowledge.reviews["revue-choix"]["decision"] = None
    assert packet_digest(review_packet(knowledge, method["canonical_key"], actor="validation")) == before
    knowledge.reviews["revue-choix"]["decision"] = "complements"
    try:
        decide_matching_packet(
            knowledge,
            method["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans le choix lié acceptée")
    assert knowledge.items[method["canonical_key"]]["status"] == "under_review"


def test_pinned_controls_enter_the_method_digest():
    knowledge, document = _world()
    case_hash = "ab" * 32
    differential_hash = "cd" * 32
    method = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.elasticity_method",
        item_type="methode",
        nature="connaissance_reutilisable",
        title_fr="Méthode d'élasticité",
        title_en="Elasticity method",
        statement="Estimer l'élasticité-prix à partir de la définition.",
        limits="Ne calcule aucun chiffre ici.",
        type_payload={
            "golden_tests": [{"path": "aqe/tests/golden/exemple.json", "hash": case_hash}],
            "differential": {"path": "sd/controle.json", "hash": differential_hash},
        },
    )
    _attach(knowledge, method, document)
    packet = review_packet(knowledge, method["canonical_key"], actor="validation")
    assert packet["controls"] == [
        {"kind": "cas de référence", "path": "aqe/tests/golden/exemple.json", "hash": case_hash},
        {"kind": "contrôle différentiel", "path": "sd/controle.json", "hash": differential_hash},
    ]
    first = packet_digest(packet)
    bare = dict(packet)
    bare["controls"] = []
    assert packet_digest(bare) != first
    html = render_review_html(knowledge, actor="validation")
    assert case_hash in html
    assert differential_hash in html
    version = knowledge.versions[method["current_version_id"]]
    version["type_payload"]["golden_tests"][0]["hash"] = "ef" * 32
    changed = review_packet(knowledge, method["canonical_key"], actor="validation")
    assert packet_digest(changed) != first


def test_the_method_version_is_part_of_the_packet_digest():
    knowledge, document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.elasticity_method",
        item_type="methode",
        nature="connaissance_reutilisable",
        title_fr="Méthode d'élasticité",
        title_en="Elasticity method",
        statement="Estimer l'élasticité-prix à partir de la définition.",
        limits="Ne calcule aucun chiffre ici.",
    )
    knowledge.attach_evidence(
        item["canonical_key"],
        actor="investigation",
        evidence_kind="methode_aqe",
        target_id="aqe.placeholder.identity",
        target_version="0.1",
        role="calcul",
    )
    first = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    row = next(iter(knowledge.evidence.values()))
    row["target_version"] = "0.2"
    second = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert first != second
    assert "version 0.2" in render_review_html(knowledge, actor="validation")


def test_an_alias_is_part_of_the_packet_digest():
    knowledge, _document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    first = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    knowledge.register_alias(
        item["canonical_key"],
        actor="investigation",
        language="fr",
        alias="élasticité",
    )
    second = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert first != second
    html = render_review_html(knowledge, actor="validation")
    assert "fr traduction « élasticité »" in html
    assert second in html


def test_the_review_note_is_part_of_the_packet_digest():
    knowledge, document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, item, document)
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    before = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    knowledge.items[item["canonical_key"]]["review_note"] = "Cas rejoué : passé."
    after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert after != before
    html = render_review_html(knowledge, actor="validation")
    assert "Cas rejoué : passé." in html
    assert after in html
    try:
        decide_matching_packet(
            knowledge,
            item["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans la note acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"
    decide_matching_packet(
        knowledge,
        item["canonical_key"],
        actor="validation",
        decision="complements",
        checklist={key: False for key in CHECKLIST_KEYS},
        packet_hash=after,
    )
    assert knowledge.items[item["canonical_key"]]["status"] == "candidate"


def test_a_revision_drops_the_previous_review_note():
    knowledge, document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, item, document)
    knowledge.items[item["canonical_key"]]["review_note"] = "Cas rejoué : passé."
    noted = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    knowledge.revise_item(
        item["canonical_key"],
        actor="investigation",
        statement="Rapport des variations relatives de quantité et de prix, à périmètre constant.",
        change_reason="Précision de portée.",
    )
    packet = review_packet(knowledge, item["canonical_key"], actor="validation")
    assert "review_note" not in packet
    assert packet_digest(packet) != noted
    assert "Cas rejoué : passé." not in render_review_html(knowledge, actor="validation")


def test_the_proposer_and_the_reviewer_are_part_of_the_packet_digest():
    knowledge, document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, item, document)
    first = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    knowledge.items[item["canonical_key"]]["reviewer"] = "validation"
    second = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert first != second
    version = knowledge.versions[item["current_version_id"]]
    version["created_by"] = "surveillance"
    third = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert third != second
    html = render_review_html(knowledge, actor="validation")
    assert "Proposant : surveillance." in html
    assert "Relecteur : validation." in html
    assert third in html


def test_a_present_scope_is_part_of_the_packet_digest():
    knowledge, document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, item, document)
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    before = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert "Portée" not in render_review_html(knowledge, actor="validation")
    knowledge.versions[item["current_version_id"]]["scope"] = {"country": "FR", "period": ""}
    after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert after != before
    html = render_review_html(knowledge, actor="validation")
    assert "Portée : country=FR." in html
    assert "period" not in html
    assert after in html
    try:
        decide_matching_packet(
            knowledge,
            item["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans la portée acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"


def test_the_version_label_is_part_of_the_packet_digest():
    knowledge, document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, item, document)
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    before = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    knowledge.versions[item["current_version_id"]]["version_label"] = "v2.0"
    after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert after != before
    html = render_review_html(knowledge, actor="validation")
    assert "version v2.0" in html
    assert after in html
    try:
        decide_matching_packet(
            knowledge,
            item["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans la version acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"


def test_the_item_type_is_part_of_the_packet_digest():
    knowledge, document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, item, document)
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    before = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    knowledge.items[item["canonical_key"]]["item_type"] = "limite"
    after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert after != before
    html = render_review_html(knowledge, actor="validation")
    assert "type limite" in html
    assert after in html
    try:
        decide_matching_packet(
            knowledge,
            item["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans le type acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"


def test_the_titles_are_part_of_the_packet_digest():
    knowledge, document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, item, document)
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    before = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    version = knowledge.versions[item["current_version_id"]]
    version["title_fr"] = "Élasticité au prix"
    french = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert french != before
    version["title_en"] = "Elasticity of demand"
    after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert after != french
    html = render_review_html(knowledge, actor="validation")
    assert "<h2>Élasticité au prix</h2>" in html
    assert "Titre anglais : Elasticity of demand." in html
    assert after in html
    try:
        decide_matching_packet(
            knowledge,
            item["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans les titres acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"


def test_a_revision_reason_is_part_of_the_packet_digest():
    knowledge, document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, item, document)
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    before = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    version = knowledge.versions[item["current_version_id"]]
    version["change_reason"] = "  "
    assert packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation")) == before
    assert "Motif" not in render_review_html(knowledge, actor="validation")
    version["change_reason"] = "Précision de portée"
    after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert after != before
    html = render_review_html(knowledge, actor="validation")
    assert "Motif : Précision de portée." in html
    assert after in html
    cited = render_citations(knowledge, [item["canonical_key"]], actor="response")
    assert "Motif : Précision de portée." in cited["html"]
    try:
        decide_matching_packet(
            knowledge,
            item["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans le motif acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"


def test_a_written_impact_is_part_of_the_packet_digest():
    knowledge, document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, item, document)
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    before = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert "Impact" not in render_review_html(knowledge, actor="validation")
    version = knowledge.versions[item["current_version_id"]]
    version["impact"] = []
    empty = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert empty != before
    assert "Impact : aucun." in render_review_html(knowledge, actor="validation")
    version["impact"] = ["ck.demand.quantity", "ck.demand.price"]
    after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert after != empty
    html = render_review_html(knowledge, actor="validation")
    assert "Impact : ck.demand.price, ck.demand.quantity." in html
    assert after in html
    cited = render_citations(knowledge, [item["canonical_key"]], actor="response")
    assert "Impact : ck.demand.price, ck.demand.quantity." in cited["html"]
    try:
        decide_matching_packet(
            knowledge,
            item["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans l'impact acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"


def test_a_citation_shows_the_type_the_titles_and_the_actors():
    knowledge, document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, item, document)
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    html = render_citations(knowledge, [item["canonical_key"]], actor="response")["html"]
    assert "type definition" in html
    assert "niveau leger" in html
    assert "Élasticité-prix de la demande" in html
    assert "Titre anglais : Price elasticity of demand." in html
    assert "Proposant : investigation." in html
    assert "Relecteur : validation." in html


def test_a_citation_shows_the_aliases_the_expiry_and_the_source_gate():
    knowledge, document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, item, document)
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    html = render_citations(knowledge, [item["canonical_key"]], actor="response")["html"]
    assert (
        "Alias : en traduction « Price elasticity of demand » ; "
        "fr canonique « Élasticité-prix de la demande »"
    ) in html
    assert "Expiration : absente." in html
    assert "Sources en soutien : crossref. KC-06 : atteint." in html
    bare = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.other_definition",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Autre définition",
        title_en="Other definition",
        statement="Énoncé distinct, sans chiffre.",
    )
    bare_html = render_citations(knowledge, [bare["canonical_key"]], actor="response")["html"]
    assert "Sources en soutien : aucune. KC-06 : non atteint." in bare_html
    assert "Expiration : absente." in bare_html


def test_a_citation_shows_the_proofs_the_controls_and_the_review_note():
    knowledge, document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, item, document)
    version = knowledge.versions[item["current_version_id"]]
    version["type_payload"] = {
        "golden_tests": [{"path": "aqe/tests/golden/extra.json", "hash": "abc"}]
    }
    knowledge.items[item["canonical_key"]]["review_note"] = "Cas rejoué : passé."
    html = render_citations(knowledge, [item["canonical_key"]], actor="response")["html"]
    assert "document (definition)" in html
    assert "document:crossref:" in html
    assert "palier 2" in html
    assert "cas de référence aqe/tests/golden/extra.json" in html
    assert "<code>abc</code>" in html
    assert "Cas rejoué : passé." in html
    assert document["document_id"] not in html
    knowledge.items[item["canonical_key"]]["review_note"] = "Cas 1 rejoué."
    try:
        render_citations(knowledge, [item["canonical_key"]], actor="response")
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "chiffre" in error.cause
    else:
        raise AssertionError("citation avec un chiffre acceptée")


def test_a_declared_case_without_a_hash_is_part_of_the_packet_digest():
    knowledge, document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, item, document)
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    before = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    knowledge.versions[item["current_version_id"]]["type_payload"] = {
        "golden_tests": [{"path": "aqe/tests/golden/extra.json"}]
    }
    packet = review_packet(knowledge, item["canonical_key"], actor="validation")
    after = packet_digest(packet)
    assert packet["declared_cases"] == ["aqe/tests/golden/extra.json"]
    assert packet["controls"] == []
    assert after != before
    html = render_review_html(knowledge, actor="validation")
    assert "Cas de référence déclarés : aqe/tests/golden/extra.json." in html
    assert after in html
    cited = render_citations(knowledge, [item["canonical_key"]], actor="response")
    assert "Cas de référence déclarés : aqe/tests/golden/extra.json." in cited["html"]
    try:
        decide_matching_packet(
            knowledge,
            item["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans le cas déclaré acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"


def test_the_nature_is_part_of_the_packet_digest():
    knowledge, document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, item, document)
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    before = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    knowledge.items[item["canonical_key"]]["nature"] = "observation"
    after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert after != before
    html = render_review_html(knowledge, actor="validation")
    assert "nature observation" in html
    assert after in html
    cited = render_citations(knowledge, [item["canonical_key"]], actor="response")
    assert "nature observation" in cited["html"]
    try:
        decide_matching_packet(
            knowledge,
            item["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans la nature acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"


def test_written_uncertainties_are_part_of_the_packet_digest():
    knowledge, document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, item, document)
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    before = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert "Incertitudes" not in render_review_html(knowledge, actor="validation")
    version = knowledge.versions[item["current_version_id"]]
    version["uncertainties"] = "  "
    assert packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation")) == before
    version["uncertainties"] = "Intervalle non chiffré"
    after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert after != before
    html = render_review_html(knowledge, actor="validation")
    assert "Incertitudes : Intervalle non chiffré." in html
    assert after in html
    cited = render_citations(knowledge, [item["canonical_key"]], actor="response")
    assert "Incertitudes : Intervalle non chiffré." in cited["html"]
    version["uncertainties"] = "écart 1"
    try:
        render_review_html(knowledge, actor="validation")
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "chiffre" in error.cause
    else:
        raise AssertionError("incertitude chiffrée affichée")
    try:
        decide_matching_packet(
            knowledge,
            item["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans les incertitudes acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"


def test_the_canonical_language_is_part_of_the_packet_digest():
    knowledge, document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, item, document)
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    before = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    knowledge.versions[item["current_version_id"]]["canonical_language"] = "en"
    after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert after != before
    html = render_review_html(knowledge, actor="validation")
    assert "Langue canonique : en." in html
    assert after in html
    cited = render_citations(knowledge, [item["canonical_key"]], actor="response")
    assert "Langue canonique : en." in cited["html"]
    try:
        decide_matching_packet(
            knowledge,
            item["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans la langue acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"


def test_a_citation_shows_the_exact_status():
    knowledge, document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    waiting = render_citations(knowledge, [item["canonical_key"]], actor="response")["html"]
    assert "statut candidate" in waiting
    assert "non validée" in waiting
    _attach(knowledge, item, document)
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    reviewing = render_citations(knowledge, [item["canonical_key"]], actor="response")["html"]
    assert "statut under_review" in reviewing
    assert "non validée" in reviewing
    assert "statut candidate" not in reviewing


def test_a_citation_shows_the_unchecked_checklist():
    knowledge, document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    html = render_citations(knowledge, [item["canonical_key"]], actor="response")["html"]
    assert "Checklist citée :" in html
    assert "Provenance identifiable : décochée" in html
    assert "Séparation faits, interprétations, hypothèses : décochée" in html
    assert html.count("décochée") == 7
    assert "cochée" not in html.replace("décochée", "")
    assert 'type="checkbox"' not in html


def test_a_recorded_divergence_is_part_of_the_packet_digest():
    knowledge, document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, item, document)
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    before = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert "Divergences" not in render_review_html(knowledge, actor="validation")
    knowledge.items[item["canonical_key"]]["divergences"] = [
        {
            "divergence_id": "div-b",
            "relation_id": "rel-b",
            "from_id": "doc-b",
            "to_id": "doc-c",
        },
        {
            "divergence_id": "div-a",
            "relation_id": "rel-a",
            "from_id": "doc-a",
            "to_id": "doc-b",
        },
    ]
    after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert after != before
    html = render_review_html(knowledge, actor="validation")
    assert "relation rel-a de doc-a vers doc-b" in html
    assert html.index("rel-a") < html.index("rel-b")
    assert after in html
    cited = render_citations(knowledge, [item["canonical_key"]], actor="response")
    assert "relation rel-a de doc-a vers doc-b" in cited["html"]
    try:
        decide_matching_packet(
            knowledge,
            item["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans la divergence acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"


def test_a_stale_english_translation_is_part_of_the_packet_digest():
    knowledge, document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, item, document)
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    before = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert "Traduction anglaise périmée." not in render_review_html(knowledge, actor="validation")
    version = knowledge.versions[item["current_version_id"]]
    version["translation_stale"] = False
    assert packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation")) == before
    version["translation_stale"] = True
    after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert after != before
    html = render_review_html(knowledge, actor="validation")
    assert "Traduction anglaise périmée." in html
    assert after in html
    cited = render_citations(knowledge, [item["canonical_key"]], actor="response")
    assert "Traduction anglaise périmée." in cited["html"]
    try:
        decide_matching_packet(
            knowledge,
            item["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans la traduction périmée acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"


def test_a_native_english_title_is_part_of_the_packet_digest():
    knowledge, document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, item, document)
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    before = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert "n'est pas une traduction" not in render_review_html(knowledge, actor="validation")
    version = knowledge.versions[item["current_version_id"]]
    version["title_en_is_translation"] = True
    assert packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation")) == before
    version["title_en_is_translation"] = False
    after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert after != before
    html = render_review_html(knowledge, actor="validation")
    assert "Le titre anglais n'est pas une traduction." in html
    assert after in html
    cited = render_citations(knowledge, [item["canonical_key"]], actor="response")
    assert "Le titre anglais n'est pas une traduction." in cited["html"]
    try:
        decide_matching_packet(
            knowledge,
            item["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans le titre natif acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"


def test_the_version_date_is_part_of_the_packet_digest():
    knowledge, document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, item, document)
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    before = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    knowledge.versions[item["current_version_id"]]["created_at"] = "2026-01-15T08:00:00Z"
    after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert after != before
    html = render_review_html(knowledge, actor="validation")
    assert "Version écrite : 2026-01-15T09:00:00+0100." in html
    assert after in html
    cited = render_citations(knowledge, [item["canonical_key"]], actor="response")
    assert "Version écrite : 2026-01-15T09:00:00+0100." in cited["html"]
    try:
        decide_matching_packet(
            knowledge,
            item["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans la date de version acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"


def test_a_newer_source_is_part_of_the_packet_digest():
    knowledge, document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, item, document)
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    before = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert "Source plus récente" not in render_review_html(knowledge, actor="validation")
    knowledge.items[item["canonical_key"]]["source_updated"] = {
        "document_id": "doc-source",
        "evidence_version": "ver-ancienne",
        "current_version": "ver-courante",
    }
    after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert after != before
    html = render_review_html(knowledge, actor="validation")
    assert "Source plus récente : version citée ver-ancienne, version courante ver-courante." in html
    assert after in html
    cited = render_citations(knowledge, [item["canonical_key"]], actor="response")
    assert "Source plus récente : version citée ver-ancienne, version courante ver-courante." in cited["html"]
    try:
        decide_matching_packet(
            knowledge,
            item["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans la source plus récente acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"


def test_a_contest_reason_is_part_of_the_packet_digest():
    knowledge, document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, item, document)
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    before = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert "Motif de contestation" not in render_review_html(knowledge, actor="validation")
    knowledge.items[item["canonical_key"]]["contest_reason"] = "Lecture contradictoire"
    after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert after != before
    html = render_review_html(knowledge, actor="validation")
    assert "Motif de contestation : Lecture contradictoire." in html
    assert after in html
    cited = render_citations(knowledge, [item["canonical_key"]], actor="response")
    assert "Motif de contestation : Lecture contradictoire." in cited["html"]
    knowledge.items[item["canonical_key"]]["contest_reason"] = "Lecture 1"
    try:
        render_review_html(knowledge, actor="validation")
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "chiffre" in error.cause
    else:
        raise AssertionError("motif chiffré affiché")
    try:
        decide_matching_packet(
            knowledge,
            item["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans le motif de contestation acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"


def test_the_verification_date_is_part_of_the_packet_digest():
    knowledge, document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, item, document)
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    before = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert "Dernière vérification : absente." in render_review_html(knowledge, actor="validation")
    version_id = knowledge.items[item["canonical_key"]]["current_version_id"]
    knowledge.versions[version_id]["last_verified_on"] = "2026-11-17"
    after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert after != before
    html = render_review_html(knowledge, actor="validation")
    assert "Dernière vérification : 2026-11-17." in html
    assert after in html
    cited = render_citations(knowledge, [item["canonical_key"]], actor="response")
    assert "Dernière vérification : 2026-11-17." in cited["html"]
    try:
        decide_matching_packet(
            knowledge,
            item["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans la date de vérification acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"


def test_a_dissent_is_part_of_the_packet_digest():
    knowledge, document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, item, document)
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    before = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert "Avis divergent" not in render_review_html(knowledge, actor="validation")
    knowledge.reviews["review-dissent"] = {
        "decision": "complements",
        "dissent": "Lecture à reprendre",
    }
    knowledge.items[item["canonical_key"]]["current_review_id"] = "review-dissent"
    after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert after != before
    html = render_review_html(knowledge, actor="validation")
    assert "Avis divergent : Lecture à reprendre." in html
    assert after in html
    cited = render_citations(knowledge, [item["canonical_key"]], actor="response")
    assert "Avis divergent : Lecture à reprendre." in cited["html"]
    knowledge.reviews["review-dissent"]["dissent"] = "Lecture 1"
    try:
        render_review_html(knowledge, actor="validation")
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "chiffre" in error.cause
    else:
        raise AssertionError("avis chiffré affiché")
    try:
        decide_matching_packet(
            knowledge,
            item["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans l'avis divergent acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"


def test_a_relation_note_is_part_of_the_packet_digest():
    knowledge, document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    other = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.income_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-revenu de la demande",
        title_en="Income elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du revenu.",
    )
    _attach(knowledge, item, document)
    _attach(knowledge, other, document)
    knowledge.add_relation(
        actor="investigation",
        from_item=item["canonical_key"],
        to_item=other["canonical_key"],
        relation="supports",
    )
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    before = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert "note «" not in render_review_html(knowledge, actor="validation")
    relation = next(iter(knowledge.relations.values()))
    relation["note"] = "Lien de lecture"
    after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert after != before
    html = render_review_html(knowledge, actor="validation")
    assert "note « Lien de lecture. »" in html
    assert after in html
    cited = render_citations(knowledge, [item["canonical_key"]], actor="response")
    assert "note « Lien de lecture. »" in cited["html"]
    relation["note"] = "Lien 1"
    try:
        render_review_html(knowledge, actor="validation")
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "chiffre" in error.cause
    else:
        raise AssertionError("note de relation chiffrée affichée")
    try:
        decide_matching_packet(
            knowledge,
            item["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans la note de relation acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"


def test_an_evidence_note_is_part_of_the_packet_digest():
    knowledge, document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, item, document)
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    before = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert "note «" not in render_review_html(knowledge, actor="validation")
    proof = next(iter(knowledge.evidence.values()))
    proof["note"] = "Lecture de la source"
    after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert after != before
    html = render_review_html(knowledge, actor="validation")
    assert "note « Lecture de la source. »" in html
    assert after in html
    cited = render_citations(knowledge, [item["canonical_key"]], actor="response")
    assert "note « Lecture de la source. »" in cited["html"]
    proof["note"] = "Lecture 1"
    try:
        render_review_html(knowledge, actor="validation")
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "chiffre" in error.cause
    else:
        raise AssertionError("note de preuve chiffrée affichée")
    try:
        decide_matching_packet(
            knowledge,
            item["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans la note de preuve acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"


def test_a_decided_checklist_is_part_of_the_packet_digest():
    knowledge, document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, item, document)
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    before = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert 'type="checkbox" checked' not in render_review_html(knowledge, actor="validation")
    checks = {key: False for key in CHECKLIST_KEYS}
    checks["provenance"] = True
    decide_matching_packet(
        knowledge,
        item["canonical_key"],
        actor="validation",
        decision="complements",
        checklist=checks,
        packet_hash=before,
    )
    card = get_item(knowledge, item["canonical_key"], actor="investigation")
    assert "empreinte citée différente du paquet courant" not in card["warnings"]
    assert card["checklist"]["provenance"] is True
    after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert after != before
    html = render_review_html(knowledge, actor="validation")
    assert 'type="checkbox" checked> Provenance identifiable' in html
    assert after in html
    cited = render_citations(knowledge, [item["canonical_key"]], actor="response")
    assert "Provenance identifiable : cochée" in cited["html"]
    review = knowledge.reviews[knowledge.items[item["canonical_key"]]["current_review_id"]]
    review["checklist"] = {key: True for key in CHECKLIST_KEYS}
    changed = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert changed != after
    again = get_item(knowledge, item["canonical_key"], actor="investigation")
    assert "empreinte citée différente du paquet courant" not in again["warnings"]
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    try:
        decide_matching_packet(
            knowledge,
            item["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans la checklist retenue acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"


def test_the_decision_time_is_part_of_the_packet_digest():
    knowledge, document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, item, document)
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    before = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert "Décision écrite" not in render_review_html(knowledge, actor="validation")
    decide_matching_packet(
        knowledge,
        item["canonical_key"],
        actor="validation",
        decision="complements",
        checklist={key: False for key in CHECKLIST_KEYS},
        packet_hash=before,
    )
    card = get_item(knowledge, item["canonical_key"], actor="investigation")
    assert "empreinte citée différente du paquet courant" not in card["warnings"]
    after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert after != before
    html = render_review_html(knowledge, actor="validation")
    assert "Décision écrite : 2026-11-17T22:00:00+0100." in html
    assert after in html
    cited = render_citations(knowledge, [item["canonical_key"]], actor="response")
    assert "Décision écrite : 2026-11-17T22:00:00+0100." in cited["html"]
    review = knowledge.reviews[knowledge.items[item["canonical_key"]]["current_review_id"]]
    review["decided_at"] = "2026-11-18T21:00:00Z"
    changed = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert changed != after
    again = get_item(knowledge, item["canonical_key"], actor="investigation")
    assert "empreinte citée différente du paquet courant" not in again["warnings"]
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    try:
        decide_matching_packet(
            knowledge,
            item["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans l'heure de décision acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"


def test_the_decision_name_is_part_of_the_packet_digest():
    knowledge, document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, item, document)
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    before = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert "Décision :" not in render_review_html(knowledge, actor="validation")
    decide_matching_packet(
        knowledge,
        item["canonical_key"],
        actor="validation",
        decision="complements",
        checklist={key: False for key in CHECKLIST_KEYS},
        packet_hash=before,
    )
    card = get_item(knowledge, item["canonical_key"], actor="investigation")
    assert "empreinte citée différente du paquet courant" not in card["warnings"]
    after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert after != before
    html = render_review_html(knowledge, actor="validation")
    assert "Décision : complements." in html
    assert after in html
    cited = render_citations(knowledge, [item["canonical_key"]], actor="response")
    assert "Décision : complements." in cited["html"]
    review = knowledge.reviews[knowledge.items[item["canonical_key"]]["current_review_id"]]
    review["decision"] = "rejet 1"
    try:
        render_review_html(knowledge, actor="validation")
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "chiffre" in error.cause
    else:
        raise AssertionError("nom de décision chiffré affiché")
    again = get_item(knowledge, item["canonical_key"], actor="investigation")
    assert "empreinte citée différente du paquet courant" not in again["warnings"]
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    try:
        decide_matching_packet(
            knowledge,
            item["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans le nom de décision acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"


def test_a_support_relation_pins_the_target_version():
    knowledge, document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    other = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.income_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-revenu de la demande",
        title_en="Income elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du revenu.",
    )
    _attach(knowledge, item, document)
    _attach(knowledge, other, document)
    knowledge.add_relation(
        actor="investigation",
        from_item=item["canonical_key"],
        to_item=other["canonical_key"],
        relation="supports",
    )
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    before = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    html = render_review_html(knowledge, actor="validation")
    assert "supports vers ck.demand.income_elasticity — v1.0" in html
    assert "dépendance" not in html
    version_id = knowledge.items[other["canonical_key"]]["current_version_id"]
    knowledge.versions[version_id]["version_label"] = "v2.0"
    after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert after != before
    html = render_review_html(knowledge, actor="validation")
    assert "supports vers ck.demand.income_elasticity — v2.0" in html
    assert after in html
    cited = render_citations(knowledge, [item["canonical_key"]], actor="response")
    assert "supports vers ck.demand.income_elasticity — v2.0" in cited["html"]
    try:
        decide_matching_packet(
            knowledge,
            item["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans la version soutenue acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"


def test_an_incoming_support_pins_the_supporter_version():
    knowledge, document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    other = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.income_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-revenu de la demande",
        title_en="Income elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du revenu.",
    )
    _attach(knowledge, item, document)
    _attach(knowledge, other, document)
    knowledge.add_relation(
        actor="investigation",
        from_item=other["canonical_key"],
        to_item=item["canonical_key"],
        relation="supports",
    )
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    before = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    html = render_review_html(knowledge, actor="validation")
    assert "supports depuis ck.demand.income_elasticity — v1.0" in html
    version_id = knowledge.items[other["canonical_key"]]["current_version_id"]
    knowledge.versions[version_id]["version_label"] = "v2.0"
    after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert after != before
    html = render_review_html(knowledge, actor="validation")
    assert "supports depuis ck.demand.income_elasticity — v2.0" in html
    assert after in html
    cited = render_citations(knowledge, [item["canonical_key"]], actor="response")
    assert "supports depuis ck.demand.income_elasticity — v2.0" in cited["html"]
    assert knowledge.items[other["canonical_key"]]["status"] == "candidate"
    assert not any(
        row["item_id"] == other["canonical_key"] for row in knowledge.queue.values()
    )
    try:
        decide_matching_packet(
            knowledge,
            item["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans la version du soutien acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"


def test_a_retraction_alert_is_part_of_the_packet_digest():
    knowledge, document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, item, document)
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    before = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert "alerte" not in render_review_html(knowledge, actor="validation")
    knowledge.library.documents[document["document_id"]]["retraction_status"] = "retractation"
    after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert after != before
    html = render_review_html(knowledge, actor="validation")
    assert "alerte retractation" in html
    assert after in html
    cited = render_citations(knowledge, [item["canonical_key"]], actor="response")
    assert "alerte retractation" in cited["html"]
    knowledge.library.documents[document["document_id"]]["retraction_status"] = "retractation 1"
    try:
        render_review_html(knowledge, actor="validation")
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "chiffre" in error.cause
    else:
        raise AssertionError("alerte chiffrée affichée")
    try:
        decide_matching_packet(
            knowledge,
            item["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans l'alerte de rétractation acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"


def test_a_document_verification_is_part_of_the_packet_digest():
    knowledge, document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, item, document)
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    before = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert " — vérification " not in render_review_html(knowledge, actor="validation")
    knowledge.library.documents[document["document_id"]]["verification_status"] = "contenu_verifie"
    after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert after != before
    html = render_review_html(knowledge, actor="validation")
    assert " — vérification contenu_verifie" in html
    assert after in html
    cited = render_citations(knowledge, [item["canonical_key"]], actor="response")
    assert " — vérification contenu_verifie" in cited["html"]
    knowledge.library.documents[document["document_id"]]["verification_status"] = "contenu 1"
    try:
        render_review_html(knowledge, actor="validation")
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "chiffre" in error.cause
    else:
        raise AssertionError("vérification chiffrée affichée")
    try:
        decide_matching_packet(
            knowledge,
            item["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans la vérification du document acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"


def test_a_restrictive_license_is_part_of_the_packet_digest():
    knowledge, document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, item, document)
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    before = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert " — licence " not in render_review_html(knowledge, actor="validation")
    knowledge.library.documents[document["document_id"]]["license_class"] = "public_protege"
    after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert after != before
    html = render_review_html(knowledge, actor="validation")
    assert " — licence public_protege" in html
    assert after in html
    cited = render_citations(knowledge, [item["canonical_key"]], actor="response")
    assert " — licence public_protege" in cited["html"]
    knowledge.library.documents[document["document_id"]]["license_class"] = "licence 1"
    try:
        render_review_html(knowledge, actor="validation")
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "chiffre" in error.cause
    else:
        raise AssertionError("licence chiffrée affichée")
    try:
        decide_matching_packet(
            knowledge,
            item["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans la licence restrictive acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"


def test_a_withheld_document_text_is_part_of_the_packet_digest():
    knowledge, _document = _world()
    stored = knowledge.library.create_document(
        actor="source_adapter",
        source_id="crossref",
        title="Note de demande",
        language="fr",
        published_on=date(2026, 1, 15),
        version_published_on=date(2026, 1, 15),
        license_class="libre",
        doc_type="article_revu",
        full_text="Note de lecture sur la demande.",
    )
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, item, stored)
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    before = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert "texte du document non stocké" not in render_review_html(knowledge, actor="validation")
    knowledge.library.documents[stored["document_id"]]["text_stored"] = False
    after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert after != before
    html = render_review_html(knowledge, actor="validation")
    assert "texte du document non stocké" in html
    assert after in html
    cited = render_citations(knowledge, [item["canonical_key"]], actor="response")
    assert "texte du document non stocké" in cited["html"]
    try:
        decide_matching_packet(
            knowledge,
            item["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans le texte non stocké acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"


def test_a_document_organization_is_part_of_the_packet_digest():
    knowledge, document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, item, document)
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    before = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert " — organisation " not in render_review_html(knowledge, actor="validation")
    knowledge.library.documents[document["document_id"]]["organization"] = "Eurostat"
    after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert after != before
    html = render_review_html(knowledge, actor="validation")
    assert " — organisation « Eurostat »" in html
    assert after in html
    cited = render_citations(knowledge, [item["canonical_key"]], actor="response")
    assert " — organisation « Eurostat »" in cited["html"]
    knowledge.library.documents[document["document_id"]]["organization"] = "Bureau 1"
    try:
        render_review_html(knowledge, actor="validation")
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "chiffre" in error.cause
    else:
        raise AssertionError("organisation chiffrée affichée")
    knowledge.library.documents[document["document_id"]]["organization"] = "Eurostat"
    try:
        decide_matching_packet(
            knowledge,
            item["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans l'organisation acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"


def test_a_document_type_is_part_of_the_packet_digest():
    knowledge, document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, item, document)
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    knowledge.library.documents[document["document_id"]]["doc_type"] = None
    before = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert " — type de document " not in render_review_html(knowledge, actor="validation")
    knowledge.library.documents[document["document_id"]]["doc_type"] = "statistique"
    after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert after != before
    html = render_review_html(knowledge, actor="validation")
    assert " — type de document statistique" in html
    assert after in html
    cited = render_citations(knowledge, [item["canonical_key"]], actor="response")
    assert " — type de document statistique" in cited["html"]
    knowledge.library.documents[document["document_id"]]["doc_type"] = "type 1"
    try:
        render_review_html(knowledge, actor="validation")
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "chiffre" in error.cause
    else:
        raise AssertionError("type de document chiffré affiché")
    knowledge.library.documents[document["document_id"]]["doc_type"] = "statistique"
    try:
        decide_matching_packet(
            knowledge,
            item["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans le type de document acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"


def test_a_document_language_is_part_of_the_packet_digest():
    knowledge, document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, item, document)
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    knowledge.library.documents[document["document_id"]]["language"] = None
    before = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert " — langue du document " not in render_review_html(knowledge, actor="validation")
    knowledge.library.documents[document["document_id"]]["language"] = "en-GB"
    after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert after != before
    html = render_review_html(knowledge, actor="validation")
    assert " — langue du document en-GB" in html
    assert after in html
    cited = render_citations(knowledge, [item["canonical_key"]], actor="response")
    assert " — langue du document en-GB" in cited["html"]
    knowledge.library.documents[document["document_id"]]["language"] = "en 1"
    try:
        render_review_html(knowledge, actor="validation")
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "chiffre" in error.cause
    else:
        raise AssertionError("langue du document chiffrée affichée")
    knowledge.library.documents[document["document_id"]]["language"] = "en-GB"
    try:
        decide_matching_packet(
            knowledge,
            item["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans la langue du document acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"


def test_a_document_version_label_is_part_of_the_packet_digest():
    knowledge, document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, item, document)
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    version_id = document["current_version_id"]
    knowledge.library.versions[version_id]["version_label"] = ""
    before = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert " — version du document " not in render_review_html(knowledge, actor="validation")
    knowledge.library.versions[version_id]["version_label"] = "v2"
    after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert after != before
    html = render_review_html(knowledge, actor="validation")
    assert " — version du document v2" in html
    assert after in html
    cited = render_citations(knowledge, [item["canonical_key"]], actor="response")
    assert " — version du document v2" in cited["html"]
    try:
        decide_matching_packet(
            knowledge,
            item["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans la version du document acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"


def test_a_passage_page_is_part_of_the_packet_digest():
    knowledge, document = _world()
    passage = knowledge.library.add_passage(
        document["current_version_id"],
        actor="source_adapter",
        text="Note de lecture sur la demande.",
        section_path="elasticite",
        position=1,
    )
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    knowledge.attach_evidence(
        item["canonical_key"],
        actor="investigation",
        evidence_kind="passage",
        target_id=passage["passage_id"],
        role="contexte",
    )
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    before = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert " — page " not in render_review_html(knowledge, actor="validation")
    stored = knowledge.library.passages[passage["passage_id"]]
    stored["page_from"] = 12
    stored["page_to"] = 12
    after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert after != before
    assert " — page 12" in render_review_html(knowledge, actor="validation")
    stored["page_to"] = 14
    spanned = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert spanned != after
    html = render_review_html(knowledge, actor="validation")
    assert " — page 12-14" in html
    assert spanned in html
    cited = render_citations(knowledge, [item["canonical_key"]], actor="response")
    assert " — page 12-14" in cited["html"]
    try:
        decide_matching_packet(
            knowledge,
            item["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans la page du passage acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"


def test_an_excerpt_is_part_of_the_packet_digest():
    knowledge, document = _world()
    passage = knowledge.library.add_passage(
        document["current_version_id"],
        actor="source_adapter",
        text="Note de lecture sur la demande.",
        section_path="elasticite",
        position=1,
    )
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    knowledge.attach_evidence(
        item["canonical_key"],
        actor="investigation",
        evidence_kind="passage",
        target_id=passage["passage_id"],
        role="contexte",
    )
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    before = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert " — extrait" not in render_review_html(knowledge, actor="validation")
    knowledge.library.passages[passage["passage_id"]]["is_excerpt"] = True
    after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert after != before
    html = render_review_html(knowledge, actor="validation")
    assert " — extrait" in html
    assert after in html
    cited = render_citations(knowledge, [item["canonical_key"]], actor="response")
    assert " — extrait" in cited["html"]
    try:
        decide_matching_packet(
            knowledge,
            item["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans l'extrait acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"


def test_an_external_identifier_is_part_of_the_packet_digest():
    knowledge, document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, item, document)
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    before = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert " — doi " not in render_review_html(knowledge, actor="validation")
    knowledge.library.documents[document["document_id"]]["external_ids"] = {
        "doi": "10.1000/demand",
    }
    after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert after != before
    html = render_review_html(knowledge, actor="validation")
    assert " — doi 10.1000/demand" in html
    assert after in html
    cited = render_citations(knowledge, [item["canonical_key"]], actor="response")
    assert " — doi 10.1000/demand" in cited["html"]
    try:
        decide_matching_packet(
            knowledge,
            item["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans l'identifiant externe acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"


def test_a_collection_time_is_part_of_the_packet_digest():
    knowledge, document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, item, document)
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    version_id = document["current_version_id"]
    knowledge.library.versions[version_id]["collected_on"] = ""
    before = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert " — collecté le " not in render_review_html(knowledge, actor="validation")
    knowledge.library.versions[version_id]["collected_on"] = "2026-11-17T21:00:00Z"
    after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert after != before
    html = render_review_html(knowledge, actor="validation")
    assert " — collecté le 2026-11-17T22:00:00+0100" in html
    assert after in html
    cited = render_citations(knowledge, [item["canonical_key"]], actor="response")
    assert " — collecté le 2026-11-17T22:00:00+0100" in cited["html"]
    try:
        decide_matching_packet(
            knowledge,
            item["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans la date de collecte acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"


def test_access_conditions_are_part_of_the_packet_digest():
    knowledge, document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, item, document)
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    before = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert " — conditions d'accès " not in render_review_html(knowledge, actor="validation")
    knowledge.library.documents[document["document_id"]]["access_conditions"] = (
        "reproduction soumise à autorisation"
    )
    after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert after != before
    html = render_review_html(knowledge, actor="validation")
    assert " — conditions d'accès « reproduction soumise à autorisation »" in html
    assert after in html
    cited = render_citations(knowledge, [item["canonical_key"]], actor="response")
    assert " — conditions d'accès « reproduction soumise à autorisation »" in cited["html"]
    try:
        decide_matching_packet(
            knowledge,
            item["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans les conditions d'accès acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"


def test_an_extraction_method_is_part_of_the_packet_digest():
    knowledge, document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, item, document)
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    version_id = document["current_version_id"]
    before = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert " — extraction " not in render_review_html(knowledge, actor="validation")
    knowledge.library.versions[version_id]["extraction_method"] = "texte_natif"
    after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert after != before
    html = render_review_html(knowledge, actor="validation")
    assert " — extraction texte_natif" in html
    assert after in html
    cited = render_citations(knowledge, [item["canonical_key"]], actor="response")
    assert " — extraction texte_natif" in cited["html"]
    knowledge.library.versions[version_id]["extraction_method"] = "ocr 1"
    try:
        render_review_html(knowledge, actor="validation")
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "chiffre" in error.cause
    else:
        raise AssertionError("extraction chiffrée affichée")
    knowledge.library.versions[version_id]["extraction_method"] = "texte_natif"
    try:
        decide_matching_packet(
            knowledge,
            item["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans la méthode d'extraction acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"


def test_a_stored_file_hash_is_part_of_the_packet_digest():
    knowledge, document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, item, document)
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    version_id = document["current_version_id"]
    before = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert " — empreinte du fichier " not in render_review_html(knowledge, actor="validation")
    knowledge.library.versions[version_id]["content_hash"] = "ab12"
    after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert after != before
    html = render_review_html(knowledge, actor="validation")
    assert " — empreinte du fichier ab12" in html
    assert after in html
    cited = render_citations(knowledge, [item["canonical_key"]], actor="response")
    assert " — empreinte du fichier ab12" in cited["html"]
    try:
        decide_matching_packet(
            knowledge,
            item["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans le fichier stocké acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"


def test_an_extraction_confidence_is_part_of_the_packet_digest():
    knowledge, document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, item, document)
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    version_id = document["current_version_id"]
    before = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert " — confiance d'extraction " not in render_review_html(knowledge, actor="validation")
    knowledge.library.versions[version_id]["extraction_confidence"] = Decimal("1")
    after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert after != before
    assert " — confiance d'extraction 1" in render_review_html(knowledge, actor="validation")
    knowledge.library.versions[version_id]["extraction_confidence"] = Decimal("0.5")
    spanned = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert spanned != after
    html = render_review_html(knowledge, actor="validation")
    assert " — confiance d'extraction 0.5" in html
    assert spanned in html
    cited = render_citations(knowledge, [item["canonical_key"]], actor="response")
    assert " — confiance d'extraction 0.5" in cited["html"]
    try:
        decide_matching_packet(
            knowledge,
            item["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans la confiance d'extraction acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"


def test_a_passage_position_is_part_of_the_packet_digest():
    knowledge, document = _world()
    passage = knowledge.library.add_passage(
        document["current_version_id"],
        actor="source_adapter",
        text="Note de lecture sur la demande.",
        section_path="elasticite",
        position=1,
    )
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    knowledge.attach_evidence(
        item["canonical_key"],
        actor="investigation",
        evidence_kind="passage",
        target_id=passage["passage_id"],
        role="contexte",
    )
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    stored = knowledge.library.passages[passage["passage_id"]]
    stored["position"] = None
    before = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert " — position " not in render_review_html(knowledge, actor="validation")
    stored["position"] = 2
    after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert after != before
    assert " — position 2" in render_review_html(knowledge, actor="validation")
    stored["position"] = 4
    spanned = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert spanned != after
    html = render_review_html(knowledge, actor="validation")
    assert " — position 4" in html
    assert spanned in html
    cited = render_citations(knowledge, [item["canonical_key"]], actor="response")
    assert " — position 4" in cited["html"]
    try:
        decide_matching_packet(
            knowledge,
            item["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans la position du passage acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"


def test_a_peer_reviewed_document_is_part_of_the_packet_digest():
    knowledge, document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, item, document)
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    stored = knowledge.library.documents[document["document_id"]]
    before = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert "évalué par les pairs" not in render_review_html(knowledge, actor="validation")
    stored["peer_reviewed"] = False
    assert packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation")) == before
    stored["peer_reviewed"] = True
    after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert after != before
    html = render_review_html(knowledge, actor="validation")
    assert " — évalué par les pairs" in html
    assert after in html
    cited = render_citations(knowledge, [item["canonical_key"]], actor="response")
    assert " — évalué par les pairs" in cited["html"]
    try:
        decide_matching_packet(
            knowledge,
            item["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans l'évaluation par les pairs acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"


def test_verified_file_numbers_are_part_of_the_packet_digest():
    knowledge, document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, item, document)
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    version = knowledge.library.versions[document["current_version_id"]]
    version["unverified_numerics"] = ["zz"]
    before = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    html = render_review_html(knowledge, actor="validation")
    assert " — chiffres du fichier vérifiés" not in html
    assert "zz" not in html
    version["numeric_verified"] = False
    assert packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation")) == before
    version["numeric_verified"] = True
    after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert after != before
    html = render_review_html(knowledge, actor="validation")
    assert " — chiffres du fichier vérifiés" in html
    assert "zz" not in html
    assert after in html
    cited = render_citations(knowledge, [item["canonical_key"]], actor="response")
    assert " — chiffres du fichier vérifiés" in cited["html"]
    assert "zz" not in cited["html"]
    try:
        decide_matching_packet(
            knowledge,
            item["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans la vérification des chiffres acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"


def test_a_stale_embedding_is_part_of_the_packet_digest():
    knowledge, document = _world()
    passage = knowledge.library.add_passage(
        document["current_version_id"],
        actor="source_adapter",
        text="Note de lecture sur la demande.",
        section_path="elasticite",
        position=1,
    )
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    knowledge.attach_evidence(
        item["canonical_key"],
        actor="investigation",
        evidence_kind="passage",
        target_id=passage["passage_id"],
        role="contexte",
    )
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    stored = knowledge.library.passages[passage["passage_id"]]
    assert _embedding_stale(knowledge, {"evidence_kind": "document", "target_id": passage["passage_id"]}) is False
    before = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert " — index vectoriel périmé" not in render_review_html(knowledge, actor="validation")
    stored["embedding_stale"] = False
    assert packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation")) == before
    stored["embedding_stale"] = True
    after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert after != before
    html = render_review_html(knowledge, actor="validation")
    assert " — index vectoriel périmé" in html
    assert after in html
    cited = render_citations(knowledge, [item["canonical_key"]], actor="response")
    assert " — index vectoriel périmé" in cited["html"]
    try:
        decide_matching_packet(
            knowledge,
            item["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans l'index vectoriel périmé acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"


def test_a_stale_embedding_on_a_cited_document_passage_enters_the_digest():
    knowledge, document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, item, document)
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    passage = knowledge.library.add_passage(
        document["current_version_id"],
        actor="source_adapter",
        text="Note de lecture.",
        section_path="elasticite",
        page_from=3,
        position=1,
        is_excerpt=True,
    )
    stored = knowledge.library.passages[passage["passage_id"]]
    before = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert " — index vectoriel périmé" not in render_review_html(knowledge, actor="validation")
    stored["embedding_stale"] = False
    assert packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation")) == before
    stored["embedding_stale"] = True
    after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert after != before
    html = render_review_html(knowledge, actor="validation")
    assert " — index vectoriel périmé" in html
    assert "Note de lecture." not in html
    assert after in html
    cited = render_citations(knowledge, [item["canonical_key"]], actor="response")
    assert " — index vectoriel périmé" in cited["html"]
    assert "Note de lecture." not in cited["html"]
    stored["embedding_stale"] = False
    assert packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation")) == before
    stored["embedding_stale"] = True
    try:
        decide_matching_packet(
            knowledge,
            item["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans l'index périmé du passage acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"


def test_an_embedding_model_is_part_of_the_packet_digest():
    knowledge, document = _world()
    passage = knowledge.library.add_passage(
        document["current_version_id"],
        actor="source_adapter",
        text="Note de lecture sur la demande.",
        section_path="elasticite",
        position=1,
    )
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    knowledge.attach_evidence(
        item["canonical_key"],
        actor="investigation",
        evidence_kind="passage",
        target_id=passage["passage_id"],
        role="contexte",
    )
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    stored = knowledge.library.passages[passage["passage_id"]]
    stored["embedding_dimension"] = 1536
    assert _embedding_model(knowledge, {"evidence_kind": "document", "target_id": passage["passage_id"]}) == ""
    before = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    html = render_review_html(knowledge, actor="validation")
    assert " — modèle d'index " not in html
    assert "1536" not in html
    stored["embedding_model"] = "mini"
    after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert after != before
    assert " — modèle d'index mini" in render_review_html(knowledge, actor="validation")
    stored["embedding_model"] = "mini-3"
    spanned = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert spanned != after
    html = render_review_html(knowledge, actor="validation")
    assert " — modèle d'index mini-3" in html
    assert "1536" not in html
    assert spanned in html
    cited = render_citations(knowledge, [item["canonical_key"]], actor="response")
    assert " — modèle d'index mini-3" in cited["html"]
    assert "1536" not in cited["html"]
    try:
        decide_matching_packet(
            knowledge,
            item["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans le modèle d'index acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"


def test_an_embedding_model_on_a_cited_document_passage_enters_the_digest():
    knowledge, document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, item, document)
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    passage = knowledge.library.add_passage(
        document["current_version_id"],
        actor="source_adapter",
        text="Note de lecture.",
        section_path="elasticite",
        page_from=3,
        position=1,
        is_excerpt=True,
    )
    stored = knowledge.library.passages[passage["passage_id"]]
    stored["embedding_dimension"] = 1536
    before = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    html = render_review_html(knowledge, actor="validation")
    assert " — modèle d'index " not in html
    assert "1536" not in html
    assert "Note de lecture." not in html
    stored["embedding_model"] = ""
    assert packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation")) == before
    stored["embedding_model"] = "mini"
    after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert after != before
    assert " — modèle d'index mini" in render_review_html(knowledge, actor="validation")
    stored["embedding_model"] = "mini-3"
    spanned = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert spanned != after
    html = render_review_html(knowledge, actor="validation")
    assert " — modèle d'index mini-3" in html
    assert "1536" not in html
    assert "Note de lecture." not in html
    assert spanned in html
    cited = render_citations(knowledge, [item["canonical_key"]], actor="response")
    assert " — modèle d'index mini-3" in cited["html"]
    assert "1536" not in cited["html"]
    assert "Note de lecture." not in cited["html"]
    stored["embedding_model"] = None
    assert packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation")) == before
    stored["embedding_model"] = "mini-3"
    try:
        decide_matching_packet(
            knowledge,
            item["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans le modèle d'index du passage acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"


def test_an_embedding_provider_on_a_cited_document_passage_enters_the_digest():
    knowledge, document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, item, document)
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    passage = knowledge.library.add_passage(
        document["current_version_id"],
        actor="source_adapter",
        text="Note de lecture.",
        section_path="elasticite",
        page_from=3,
        position=1,
        is_excerpt=True,
    )
    stored = knowledge.library.passages[passage["passage_id"]]
    stored["embedding_dimension"] = 1536
    stored["embedding_model"] = "mini"
    knowledge.library.register_embedding_model(
        actor="surveillance",
        embedding_model_id="mini",
        provider="maison",
        model="mini",
        dimension=1536,
    )
    recorded = knowledge.library.embedding_models["mini"]
    recorded["provider"] = ""
    before = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    html = render_review_html(knowledge, actor="validation")
    assert "fournisseur-index" not in html
    assert " — modèle d'index mini" in html
    assert "1536" not in html
    assert "Note de lecture." not in html
    recorded["provider"] = "maison"
    after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert after != before
    html = render_review_html(knowledge, actor="validation")
    assert " — fournisseur-index maison" in html
    assert " — modèle d'index mini" in html
    assert "1536" not in html
    assert "Note de lecture." not in html
    assert after in html
    cited = render_citations(knowledge, [item["canonical_key"]], actor="response")
    assert " — fournisseur-index maison" in cited["html"]
    assert "1536" not in cited["html"]
    assert "Note de lecture." not in cited["html"]
    recorded["provider"] = "m2"
    try:
        render_review_html(knowledge, actor="validation")
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "chiffre" in error.cause
    else:
        raise AssertionError("fournisseur d'index chiffré affiché")
    recorded["provider"] = "atelier"
    spanned = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert spanned != after
    assert " — fournisseur-index atelier" in render_review_html(knowledge, actor="validation")
    recorded["provider"] = ""
    assert packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation")) == before
    recorded["provider"] = "maison"
    try:
        decide_matching_packet(
            knowledge,
            item["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans le fournisseur d'index acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"


def test_an_embedding_provider_on_passage_evidence_enters_the_digest():
    knowledge, document = _world()
    passage = knowledge.library.add_passage(
        document["current_version_id"],
        actor="source_adapter",
        text="Note de lecture sur la demande.",
        section_path="elasticite",
        position=1,
    )
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    knowledge.attach_evidence(
        item["canonical_key"],
        actor="investigation",
        evidence_kind="passage",
        target_id=passage["passage_id"],
        role="contexte",
    )
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    stored = knowledge.library.passages[passage["passage_id"]]
    stored["embedding_dimension"] = 1536
    stored["embedding_model"] = "mini"
    knowledge.library.register_embedding_model(
        actor="surveillance",
        embedding_model_id="mini",
        provider="maison",
        model="mini",
        dimension=1536,
    )
    recorded = knowledge.library.embedding_models["mini"]
    recorded["provider"] = ""
    before = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert "fournisseur-index" not in render_review_html(knowledge, actor="validation")
    assert "1536" not in render_review_html(knowledge, actor="validation")
    recorded["provider"] = "maison"
    after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert after != before
    html = render_review_html(knowledge, actor="validation")
    assert " — fournisseur-index maison" in html
    assert " — modèle d'index mini" in html
    assert "1536" not in html
    cited = render_citations(knowledge, [item["canonical_key"]], actor="response")
    assert " — fournisseur-index maison" in cited["html"]
    assert "1536" not in cited["html"]
    recorded["provider"] = ""
    assert packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation")) == before
    recorded["provider"] = "maison"
    try:
        decide_matching_packet(
            knowledge,
            item["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans le fournisseur d'index du passage acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"


def test_an_embedding_model_name_on_a_cited_document_passage_enters_the_digest():
    knowledge, document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, item, document)
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    passage = knowledge.library.add_passage(
        document["current_version_id"],
        actor="source_adapter",
        text="Note de lecture.",
        section_path="elasticite",
        page_from=3,
        position=1,
        is_excerpt=True,
    )
    stored = knowledge.library.passages[passage["passage_id"]]
    stored["embedding_dimension"] = 1536
    stored["embedding_model"] = "mini"
    knowledge.library.register_embedding_model(
        actor="surveillance",
        embedding_model_id="mini",
        provider="maison",
        model="mini",
        dimension=1536,
    )
    recorded = knowledge.library.embedding_models["mini"]
    before = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    html = render_review_html(knowledge, actor="validation")
    assert "nom-index" not in html
    assert " — modèle d'index mini" in html
    assert "1536" not in html
    assert "Note de lecture." not in html
    recorded["model"] = ""
    assert packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation")) == before
    recorded["model"] = "large"
    after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert after != before
    html = render_review_html(knowledge, actor="validation")
    assert " — nom-index large" in html
    assert " — modèle d'index mini" in html
    assert "1536" not in html
    assert "Note de lecture." not in html
    assert after in html
    cited = render_citations(knowledge, [item["canonical_key"]], actor="response")
    assert " — nom-index large" in cited["html"]
    assert "1536" not in cited["html"]
    assert "Note de lecture." not in cited["html"]
    recorded["model"] = "large-3"
    spanned = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert spanned != after
    assert " — nom-index large-3" in render_review_html(knowledge, actor="validation")
    assert "1536" not in render_review_html(knowledge, actor="validation")
    recorded["model"] = "mini"
    assert packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation")) == before
    recorded["model"] = "large"
    try:
        decide_matching_packet(
            knowledge,
            item["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans le nom d'index acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"


def test_an_embedding_model_name_on_passage_evidence_enters_the_digest():
    knowledge, document = _world()
    passage = knowledge.library.add_passage(
        document["current_version_id"],
        actor="source_adapter",
        text="Note de lecture sur la demande.",
        section_path="elasticite",
        position=1,
    )
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    knowledge.attach_evidence(
        item["canonical_key"],
        actor="investigation",
        evidence_kind="passage",
        target_id=passage["passage_id"],
        role="contexte",
    )
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    stored = knowledge.library.passages[passage["passage_id"]]
    stored["embedding_dimension"] = 1536
    stored["embedding_model"] = "mini"
    knowledge.library.register_embedding_model(
        actor="surveillance",
        embedding_model_id="mini",
        provider="maison",
        model="mini",
        dimension=1536,
    )
    recorded = knowledge.library.embedding_models["mini"]
    before = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert "nom-index" not in render_review_html(knowledge, actor="validation")
    assert "1536" not in render_review_html(knowledge, actor="validation")
    recorded["model"] = "large"
    after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert after != before
    html = render_review_html(knowledge, actor="validation")
    assert " — nom-index large" in html
    assert " — modèle d'index mini" in html
    assert "1536" not in html
    cited = render_citations(knowledge, [item["canonical_key"]], actor="response")
    assert " — nom-index large" in cited["html"]
    assert "1536" not in cited["html"]
    recorded["model"] = "mini"
    assert packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation")) == before
    recorded["model"] = "large"
    try:
        decide_matching_packet(
            knowledge,
            item["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans le nom d'index du passage acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"


def test_an_embedding_registration_date_on_a_cited_document_passage_enters_the_digest():
    knowledge, document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, item, document)
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    passage = knowledge.library.add_passage(
        document["current_version_id"],
        actor="source_adapter",
        text="Note de lecture.",
        section_path="elasticite",
        page_from=3,
        position=1,
        is_excerpt=True,
    )
    stored = knowledge.library.passages[passage["passage_id"]]
    stored["embedding_dimension"] = 1536
    stored["embedding_model"] = "mini"
    knowledge.library.register_embedding_model(
        actor="surveillance",
        embedding_model_id="mini",
        provider="maison",
        model="mini",
        dimension=1536,
    )
    recorded = knowledge.library.embedding_models["mini"]
    recorded["registered_on"] = ""
    before = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    html = render_review_html(knowledge, actor="validation")
    assert "index enregistré" not in html
    assert "1536" not in html
    assert "Note de lecture." not in html
    recorded["registered_on"] = "2026-11-17"
    after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert after != before
    html = render_review_html(knowledge, actor="validation")
    assert " — index enregistré le 2026-11-17" in html
    assert "T21:00:00Z" not in html
    assert "1536" not in html
    assert "Note de lecture." not in html
    assert after in html
    cited = render_citations(knowledge, [item["canonical_key"]], actor="response")
    assert " — index enregistré le 2026-11-17" in cited["html"]
    assert "1536" not in cited["html"]
    assert "Note de lecture." not in cited["html"]
    recorded["registered_on"] = "2026-11-17T21:00:00Z"
    try:
        render_review_html(knowledge, actor="validation")
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "date" in error.cause
    else:
        raise AssertionError("date d'index illisible affichée")
    recorded["registered_on"] = "2026-06-01"
    spanned = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert spanned != after
    assert " — index enregistré le 2026-06-01" in render_review_html(knowledge, actor="validation")
    recorded["registered_on"] = ""
    assert packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation")) == before
    recorded["registered_on"] = "2026-11-17"
    try:
        decide_matching_packet(
            knowledge,
            item["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans la date d'index acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"


def test_an_embedding_registration_date_on_passage_evidence_enters_the_digest():
    knowledge, document = _world()
    passage = knowledge.library.add_passage(
        document["current_version_id"],
        actor="source_adapter",
        text="Note de lecture sur la demande.",
        section_path="elasticite",
        position=1,
    )
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    knowledge.attach_evidence(
        item["canonical_key"],
        actor="investigation",
        evidence_kind="passage",
        target_id=passage["passage_id"],
        role="contexte",
    )
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    stored = knowledge.library.passages[passage["passage_id"]]
    stored["embedding_dimension"] = 1536
    stored["embedding_model"] = "mini"
    knowledge.library.register_embedding_model(
        actor="surveillance",
        embedding_model_id="mini",
        provider="maison",
        model="mini",
        dimension=1536,
    )
    recorded = knowledge.library.embedding_models["mini"]
    recorded["registered_on"] = ""
    before = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert "index enregistré" not in render_review_html(knowledge, actor="validation")
    recorded["registered_on"] = "2026-11-17"
    after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert after != before
    html = render_review_html(knowledge, actor="validation")
    assert " — index enregistré le 2026-11-17" in html
    assert "T21:00:00Z" not in html
    assert "1536" not in html
    cited = render_citations(knowledge, [item["canonical_key"]], actor="response")
    assert " — index enregistré le 2026-11-17" in cited["html"]
    assert "1536" not in cited["html"]
    recorded["registered_on"] = ""
    assert packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation")) == before
    recorded["registered_on"] = "2026-11-17"
    try:
        decide_matching_packet(
            knowledge,
            item["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans la date d'index du passage acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"


def test_an_inactive_embedding_model_on_a_cited_document_passage_enters_the_digest():
    knowledge, document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, item, document)
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    passage = knowledge.library.add_passage(
        document["current_version_id"],
        actor="source_adapter",
        text="Note de lecture.",
        section_path="elasticite",
        page_from=3,
        position=1,
        is_excerpt=True,
    )
    stored = knowledge.library.passages[passage["passage_id"]]
    stored["embedding_dimension"] = 1536
    stored["embedding_model"] = "mini"
    knowledge.library.register_embedding_model(
        actor="surveillance",
        embedding_model_id="mini",
        provider="maison",
        model="mini",
        dimension=1536,
    )
    recorded = knowledge.library.embedding_models["mini"]
    before = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    html = render_review_html(knowledge, actor="validation")
    assert "index inactif" not in html
    assert "1536" not in html
    assert "Note de lecture." not in html
    recorded["active"] = "non"
    try:
        render_review_html(knowledge, actor="validation")
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "état" in error.cause
    else:
        raise AssertionError("état d'index illisible affiché")
    recorded["active"] = False
    after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert after != before
    html = render_review_html(knowledge, actor="validation")
    assert " — index inactif" in html
    assert "1536" not in html
    assert "Note de lecture." not in html
    assert after in html
    cited = render_citations(knowledge, [item["canonical_key"]], actor="response")
    assert " — index inactif" in cited["html"]
    assert "1536" not in cited["html"]
    assert "Note de lecture." not in cited["html"]
    recorded["active"] = True
    assert packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation")) == before
    recorded["active"] = False
    try:
        decide_matching_packet(
            knowledge,
            item["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans l'index inactif acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"


def test_an_inactive_embedding_model_on_passage_evidence_enters_the_digest():
    knowledge, document = _world()
    passage = knowledge.library.add_passage(
        document["current_version_id"],
        actor="source_adapter",
        text="Note de lecture sur la demande.",
        section_path="elasticite",
        position=1,
    )
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    knowledge.attach_evidence(
        item["canonical_key"],
        actor="investigation",
        evidence_kind="passage",
        target_id=passage["passage_id"],
        role="contexte",
    )
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    stored = knowledge.library.passages[passage["passage_id"]]
    stored["embedding_dimension"] = 1536
    stored["embedding_model"] = "mini"
    knowledge.library.register_embedding_model(
        actor="surveillance",
        embedding_model_id="mini",
        provider="maison",
        model="mini",
        dimension=1536,
    )
    recorded = knowledge.library.embedding_models["mini"]
    before = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert "index inactif" not in render_review_html(knowledge, actor="validation")
    recorded["active"] = False
    after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert after != before
    html = render_review_html(knowledge, actor="validation")
    assert " — index inactif" in html
    assert "1536" not in html
    cited = render_citations(knowledge, [item["canonical_key"]], actor="response")
    assert " — index inactif" in cited["html"]
    assert "1536" not in cited["html"]
    recorded["active"] = True
    assert packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation")) == before
    recorded["active"] = False
    try:
        decide_matching_packet(
            knowledge,
            item["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans l'index inactif du passage acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"


def test_embedding_notes_on_a_cited_document_passage_enter_the_digest():
    knowledge, document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, item, document)
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    passage = knowledge.library.add_passage(
        document["current_version_id"],
        actor="source_adapter",
        text="Note de lecture.",
        section_path="elasticite",
        page_from=3,
        position=1,
        is_excerpt=True,
    )
    stored = knowledge.library.passages[passage["passage_id"]]
    stored["embedding_dimension"] = 1536
    stored["embedding_model"] = "mini"
    knowledge.library.register_embedding_model(
        actor="surveillance",
        embedding_model_id="mini",
        provider="maison",
        model="mini",
        dimension=1536,
    )
    recorded = knowledge.library.embedding_models["mini"]
    before = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    html = render_review_html(knowledge, actor="validation")
    assert "note-index" not in html
    assert "1536" not in html
    assert "Note de lecture." not in html
    recorded["notes"] = ""
    assert packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation")) == before
    recorded["notes"] = "lecture interne"
    after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert after != before
    html = render_review_html(knowledge, actor="validation")
    assert " — note-index « lecture interne »" in html
    assert "1536" not in html
    assert "Note de lecture." not in html
    assert after in html
    cited = render_citations(knowledge, [item["canonical_key"]], actor="response")
    assert " — note-index « lecture interne »" in cited["html"]
    assert "1536" not in cited["html"]
    assert "Note de lecture." not in cited["html"]
    recorded["notes"] = "lecture 2"
    try:
        render_review_html(knowledge, actor="validation")
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "chiffre" in error.cause
    else:
        raise AssertionError("note d'index chiffrée affichée")
    recorded["notes"] = "autre lecture"
    spanned = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert spanned != after
    assert " — note-index « autre lecture »" in render_review_html(knowledge, actor="validation")
    recorded["notes"] = ""
    assert packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation")) == before
    recorded["notes"] = "lecture interne"
    try:
        decide_matching_packet(
            knowledge,
            item["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans la note d'index acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"


def test_embedding_notes_on_passage_evidence_enter_the_digest():
    knowledge, document = _world()
    passage = knowledge.library.add_passage(
        document["current_version_id"],
        actor="source_adapter",
        text="Note de lecture sur la demande.",
        section_path="elasticite",
        position=1,
    )
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    knowledge.attach_evidence(
        item["canonical_key"],
        actor="investigation",
        evidence_kind="passage",
        target_id=passage["passage_id"],
        role="contexte",
    )
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    stored = knowledge.library.passages[passage["passage_id"]]
    stored["embedding_dimension"] = 1536
    stored["embedding_model"] = "mini"
    knowledge.library.register_embedding_model(
        actor="surveillance",
        embedding_model_id="mini",
        provider="maison",
        model="mini",
        dimension=1536,
    )
    recorded = knowledge.library.embedding_models["mini"]
    before = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert "note-index" not in render_review_html(knowledge, actor="validation")
    recorded["notes"] = "lecture interne"
    after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert after != before
    html = render_review_html(knowledge, actor="validation")
    assert " — note-index « lecture interne »" in html
    assert "1536" not in html
    cited = render_citations(knowledge, [item["canonical_key"]], actor="response")
    assert " — note-index « lecture interne »" in cited["html"]
    assert "1536" not in cited["html"]
    recorded["notes"] = None
    assert packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation")) == before
    recorded["notes"] = "lecture interne"
    try:
        decide_matching_packet(
            knowledge,
            item["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans la note d'index du passage acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"


def test_a_document_abstract_is_part_of_the_packet_digest():
    knowledge, document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, item, document)
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    stored = knowledge.library.documents[document["document_id"]]
    before = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert " — résumé " not in render_review_html(knowledge, actor="validation")
    stored["abstract"] = "Note de lecture sur la demande."
    after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert after != before
    assert " — résumé « Note de lecture sur la demande. »" in render_review_html(
        knowledge, actor="validation"
    )
    stored["abstract"] = "Note 2."
    try:
        render_review_html(knowledge, actor="validation")
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "chiffre" in error.cause
    else:
        raise AssertionError("résumé chiffré affiché")
    stored["abstract"] = "Note de lecture sur le prix."
    spanned = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert spanned != after
    html = render_review_html(knowledge, actor="validation")
    assert " — résumé « Note de lecture sur le prix. »" in html
    assert spanned in html
    cited = render_citations(knowledge, [item["canonical_key"]], actor="response")
    assert " — résumé « Note de lecture sur le prix. »" in cited["html"]
    try:
        decide_matching_packet(
            knowledge,
            item["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans le résumé acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"


def test_document_domains_are_part_of_the_packet_digest():
    knowledge, document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, item, document)
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    stored = knowledge.library.documents[document["document_id"]]
    before = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert " — domaine " not in render_review_html(knowledge, actor="validation")
    stored["domain_tags"] = ["demande"]
    after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert after != before
    assert " — domaine « demande »" in render_review_html(knowledge, actor="validation")
    stored["domain_tags"] = ["demande", "prix 2"]
    try:
        render_review_html(knowledge, actor="validation")
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "chiffre" in error.cause
    else:
        raise AssertionError("domaine chiffré affiché")
    stored["domain_tags"] = ["prix", "demande"]
    spanned = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert spanned != after
    html = render_review_html(knowledge, actor="validation")
    assert " — domaine « prix » ; « demande »" in html
    assert spanned in html
    cited = render_citations(knowledge, [item["canonical_key"]], actor="response")
    assert " — domaine « prix » ; « demande »" in cited["html"]
    try:
        decide_matching_packet(
            knowledge,
            item["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans les domaines acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"


def test_a_bibliography_is_part_of_the_packet_digest():
    knowledge, document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, item, document)
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    version = knowledge.library.versions[document["current_version_id"]]
    before = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert " — bibliographie " not in render_review_html(knowledge, actor="validation")
    version["references"] = ["Manuel Eurostat."]
    after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert after != before
    assert " — bibliographie « Manuel Eurostat. »" in render_review_html(knowledge, actor="validation")
    version["references"] = ["Manuel Eurostat.", "Edition 2024."]
    spanned = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert spanned != after
    html = render_review_html(knowledge, actor="validation")
    assert " — bibliographie « Manuel Eurostat. » ; « Edition 2024. »" in html
    assert "%" not in html
    assert spanned in html
    cited = render_citations(knowledge, [item["canonical_key"]], actor="response")
    assert " — bibliographie « Manuel Eurostat. » ; « Edition 2024. »" in cited["html"]
    assert "%" not in cited["html"]
    try:
        decide_matching_packet(
            knowledge,
            item["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans la bibliographie acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"


def test_a_declared_method_is_part_of_the_packet_digest():
    knowledge, document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.identity",
        item_type="methode",
        nature="connaissance_reutilisable",
        title_fr="Identité",
        title_en="Identity",
        statement="La grandeur fournie est renvoyée telle quelle.",
        limits="Aucun calcul.",
    )
    _attach(knowledge, item, document)
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    version = knowledge.versions[item["current_version_id"]]
    before = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert "Méthode déclarée" not in render_review_html(knowledge, actor="validation")
    version["type_payload"] = {"method_id": "aqe.placeholder.identity", "method_version": "0.1"}
    after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert after != before
    html = render_review_html(knowledge, actor="validation")
    assert "Méthode déclarée : aqe.placeholder.identity 0.1." in html
    assert "18.9" not in html
    version["type_payload"] = {"method_id": "aqe.placeholder.identity", "method_version": "0.2"}
    spanned = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert spanned != after
    html = render_review_html(knowledge, actor="validation")
    assert "Méthode déclarée : aqe.placeholder.identity 0.2." in html
    assert spanned in html
    cited = render_citations(knowledge, [item["canonical_key"]], actor="response")
    assert "Méthode déclarée : aqe.placeholder.identity 0.2." in cited["html"]
    try:
        decide_matching_packet(
            knowledge,
            item["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans la méthode déclarée acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"


def test_a_source_name_is_part_of_the_packet_digest():
    knowledge, document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, item, document)
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    stored = knowledge.governance.sources["crossref"]
    stored["name"] = ""
    before = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert " — nom " not in render_review_html(knowledge, actor="validation")
    stored["name"] = "Crossref"
    after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert after != before
    assert " — nom Crossref" in render_review_html(knowledge, actor="validation")
    stored["name"] = "Crossref 2"
    try:
        render_review_html(knowledge, actor="validation")
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "chiffre" in error.cause
    else:
        raise AssertionError("nom de source chiffré affiché")
    stored["name"] = "Bureau Crossref"
    spanned = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert spanned != after
    html = render_review_html(knowledge, actor="validation")
    assert " — nom Bureau Crossref" in html
    assert spanned in html
    cited = render_citations(knowledge, [item["canonical_key"]], actor="response")
    assert " — nom Bureau Crossref" in cited["html"]
    try:
        decide_matching_packet(
            knowledge,
            item["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans le nom de source acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"


def test_a_provider_kind_is_part_of_the_packet_digest():
    knowledge, document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, item, document)
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    stored = knowledge.governance.sources["crossref"]
    stored["provider_kind"] = ""
    before = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert " — fournisseur " not in render_review_html(knowledge, actor="validation")
    stored["provider_kind"] = "documents"
    after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert after != before
    assert " — fournisseur documents" in render_review_html(knowledge, actor="validation")
    stored["provider_kind"] = "documents 2"
    try:
        render_review_html(knowledge, actor="validation")
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "chiffre" in error.cause
    else:
        raise AssertionError("genre de fournisseur chiffré affiché")
    stored["provider_kind"] = "actualites"
    spanned = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert spanned != after
    html = render_review_html(knowledge, actor="validation")
    assert " — fournisseur actualites" in html
    assert "CC BY" not in html
    assert spanned in html
    cited = render_citations(knowledge, [item["canonical_key"]], actor="response")
    assert " — fournisseur actualites" in cited["html"]
    assert "CC BY" not in cited["html"]
    try:
        decide_matching_packet(
            knowledge,
            item["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans le genre de fournisseur acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"


def test_an_access_method_is_part_of_the_packet_digest():
    knowledge, document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, item, document)
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    stored = knowledge.governance.sources["crossref"]
    stored["access_method"] = ""
    before = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert " — accès " not in render_review_html(knowledge, actor="validation")
    stored["access_method"] = "manuel"
    after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert after != before
    assert " — accès manuel" in render_review_html(knowledge, actor="validation")
    stored["access_method"] = "manuel 2"
    try:
        render_review_html(knowledge, actor="validation")
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "chiffre" in error.cause
    else:
        raise AssertionError("mode d'accès chiffré affiché")
    stored["access_method"] = "rss"
    spanned = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert spanned != after
    html = render_review_html(knowledge, actor="validation")
    assert " — accès rss" in html
    assert "CC BY" not in html
    assert spanned in html
    cited = render_citations(knowledge, [item["canonical_key"]], actor="response")
    assert " — accès rss" in cited["html"]
    assert "CC BY" not in cited["html"]
    try:
        decide_matching_packet(
            knowledge,
            item["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans le mode d'accès acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"


def test_a_source_address_is_part_of_the_packet_digest():
    knowledge, document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, item, document)
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    stored = knowledge.governance.sources["crossref"]
    stored["base_url"] = ""
    before = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert " — adresse " not in render_review_html(knowledge, actor="validation")
    stored["base_url"] = "https://exemple.test/manuel"
    after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert after != before
    assert " — adresse https://exemple.test/manuel" in render_review_html(knowledge, actor="validation")
    stored["base_url"] = "https://exemple.test/manuel/v1"
    spanned = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert spanned != after
    html = render_review_html(knowledge, actor="validation")
    assert " — adresse https://exemple.test/manuel/v1" in html
    assert "%" not in html
    assert "CC BY" not in html
    assert spanned in html
    cited = render_citations(knowledge, [item["canonical_key"]], actor="response")
    assert " — adresse https://exemple.test/manuel/v1" in cited["html"]
    assert "%" not in cited["html"]
    try:
        decide_matching_packet(
            knowledge,
            item["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans l'adresse de source acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"


def test_required_authentication_is_part_of_the_packet_digest():
    knowledge, document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, item, document)
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    stored = knowledge.governance.sources["crossref"]
    stored["auth_required"] = False
    stored["key_ref"] = "EXEMPLE_CLE"
    before = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    html = render_review_html(knowledge, actor="validation")
    assert " — authentification requise" not in html
    assert "EXEMPLE_CLE" not in html
    stored["auth_required"] = True
    after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert after != before
    html = render_review_html(knowledge, actor="validation")
    assert " — authentification requise" in html
    assert "EXEMPLE_CLE" not in html
    assert "CC BY" not in html
    assert after in html
    cited = render_citations(knowledge, [item["canonical_key"]], actor="response")
    assert " — authentification requise" in cited["html"]
    assert "EXEMPLE_CLE" not in cited["html"]
    stored["auth_required"] = False
    assert packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation")) == before
    stored["auth_required"] = True
    try:
        decide_matching_packet(
            knowledge,
            item["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans l'authentification acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"


def test_source_terms_address_is_part_of_the_packet_digest():
    knowledge, document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, item, document)
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    stored = knowledge.governance.sources["crossref"]
    stored["terms_url"] = ""
    stored["key_ref"] = "EXEMPLE_CLE"
    stored["rate_limit_note"] = "CC BY 4.0"
    before = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    html = render_review_html(knowledge, actor="validation")
    assert " — conditions https" not in html
    assert "EXEMPLE_CLE" not in html
    assert "CC BY" not in html
    stored["terms_url"] = "https://exemple.test/conditions"
    after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert after != before
    stored["terms_url"] = "https://exemple.test/conditions/v1"
    spanned = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert spanned != after
    html = render_review_html(knowledge, actor="validation")
    assert " — conditions https://exemple.test/conditions/v1" in html
    assert "EXEMPLE_CLE" not in html
    assert "CC BY" not in html
    assert "%" not in html
    assert spanned in html
    cited = render_citations(knowledge, [item["canonical_key"]], actor="response")
    assert " — conditions https://exemple.test/conditions/v1" in cited["html"]
    assert "EXEMPLE_CLE" not in cited["html"]
    assert "CC BY" not in cited["html"]
    try:
        decide_matching_packet(
            knowledge,
            item["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans l'adresse des conditions acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"


def test_the_terms_check_date_is_part_of_the_packet_digest():
    knowledge, document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, item, document)
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    stored = knowledge.governance.sources["crossref"]
    stored["terms_checked_on"] = ""
    stored["key_ref"] = "EXEMPLE_CLE"
    stored["rate_limit_note"] = "CC BY 4.0"
    before = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    html = render_review_html(knowledge, actor="validation")
    assert " — conditions vérifiées le " not in html
    assert "EXEMPLE_CLE" not in html
    assert "CC BY" not in html
    stored["terms_checked_on"] = "2026-11-17"
    after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert after != before
    stored["terms_checked_on"] = "2026-11-18"
    spanned = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert spanned != after
    html = render_review_html(knowledge, actor="validation")
    assert " — conditions vérifiées le 2026-11-18" in html
    assert "EXEMPLE_CLE" not in html
    assert "CC BY" not in html
    assert "%" not in html
    assert spanned in html
    cited = render_citations(knowledge, [item["canonical_key"]], actor="response")
    assert " — conditions vérifiées le 2026-11-18" in cited["html"]
    assert "EXEMPLE_CLE" not in cited["html"]
    assert "CC BY" not in cited["html"]
    try:
        decide_matching_packet(
            knowledge,
            item["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans la date de vérification acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"


def test_a_source_health_is_part_of_the_packet_digest():
    knowledge, document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, item, document)
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    stored = knowledge.governance.sources["crossref"]
    stored["health_status"] = None
    stored["key_ref"] = "EXEMPLE_CLE"
    stored["rate_limit_note"] = "CC BY 4.0"
    before = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    html = render_review_html(knowledge, actor="validation")
    assert " — santé " not in html
    assert "EXEMPLE_CLE" not in html
    assert "CC BY" not in html
    stored["health_status"] = "ok"
    after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert after != before
    assert " — santé ok" in render_review_html(knowledge, actor="validation")
    stored["health_status"] = "ok 2"
    try:
        render_review_html(knowledge, actor="validation")
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "chiffre" in error.cause
    else:
        raise AssertionError("état de santé chiffré affiché")
    stored["health_status"] = "en_panne"
    spanned = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert spanned != after
    html = render_review_html(knowledge, actor="validation")
    assert " — santé en_panne" in html
    assert "EXEMPLE_CLE" not in html
    assert "CC BY" not in html
    assert spanned in html
    cited = render_citations(knowledge, [item["canonical_key"]], actor="response")
    assert " — santé en_panne" in cited["html"]
    assert "EXEMPLE_CLE" not in cited["html"]
    assert "CC BY" not in cited["html"]
    try:
        decide_matching_packet(
            knowledge,
            item["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans l'état de santé acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"


def test_a_last_success_is_part_of_the_packet_digest():
    knowledge, document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, item, document)
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    stored = knowledge.governance.sources["crossref"]
    stored["last_success_at"] = None
    stored["key_ref"] = "EXEMPLE_CLE"
    stored["rate_limit_note"] = "CC BY 4.0"
    before = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    html = render_review_html(knowledge, actor="validation")
    assert " — dernier succès le " not in html
    assert "EXEMPLE_CLE" not in html
    assert "CC BY" not in html
    stored["last_success_at"] = "2026-11-17T21:00:00Z"
    after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert after != before
    assert " — dernier succès le 2026-11-17T22:00:00+0100" in render_review_html(
        knowledge, actor="validation"
    )
    stored["last_success_at"] = "2026-11-17T20:00:00Z"
    spanned = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert spanned != after
    html = render_review_html(knowledge, actor="validation")
    assert " — dernier succès le 2026-11-17T21:00:00+0100" in html
    assert "2026-11-17T20:00:00Z" not in html
    assert "EXEMPLE_CLE" not in html
    assert "CC BY" not in html
    assert "%" not in html
    assert spanned in html
    cited = render_citations(knowledge, [item["canonical_key"]], actor="response")
    assert " — dernier succès le 2026-11-17T21:00:00+0100" in cited["html"]
    assert "EXEMPLE_CLE" not in cited["html"]
    assert "CC BY" not in cited["html"]
    try:
        decide_matching_packet(
            knowledge,
            item["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans le dernier succès acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"


def test_a_test_source_mark_is_part_of_the_packet_digest():
    knowledge, document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, item, document)
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    stored = knowledge.governance.sources["crossref"]
    stored["is_test"] = False
    stored["key_ref"] = "EXEMPLE_CLE"
    stored["rate_limit_note"] = "CC BY 4.0"
    before = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    html = render_review_html(knowledge, actor="validation")
    assert " — source de test" not in html
    assert "EXEMPLE_CLE" not in html
    assert "CC BY" not in html
    stored["is_test"] = True
    after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert after != before
    html = render_review_html(knowledge, actor="validation")
    assert " — source de test" in html
    assert "EXEMPLE_CLE" not in html
    assert "CC BY" not in html
    assert after in html
    cited = render_citations(knowledge, [item["canonical_key"]], actor="response")
    assert " — source de test" in cited["html"]
    assert "EXEMPLE_CLE" not in cited["html"]
    stored["is_test"] = False
    assert packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation")) == before
    stored["is_test"] = True
    try:
        decide_matching_packet(
            knowledge,
            item["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans la marque de test acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"


def test_a_missing_document_tier_uses_the_source_registry():
    knowledge, document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, item, document)
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    stored_document = knowledge.library.documents[document["document_id"]]
    source = knowledge.governance.sources["crossref"]
    carried = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert " — palier 2" in render_review_html(knowledge, actor="validation")
    stored_document["tier"] = None
    assert packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation")) == carried
    assert " — palier 2" in render_review_html(knowledge, actor="validation")
    source["tier"] = 1
    shifted = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert shifted != carried
    html = render_review_html(knowledge, actor="validation")
    assert " — palier 1" in html
    assert "%" not in html
    assert shifted in html
    cited = render_citations(knowledge, [item["canonical_key"]], actor="response")
    assert " — palier 1" in cited["html"]
    stored_document["tier"] = 4
    spanned = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert spanned != shifted
    html = render_review_html(knowledge, actor="validation")
    assert " — palier 4" in html
    assert " — palier 1" not in html
    try:
        decide_matching_packet(
            knowledge,
            item["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=carried,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans le palier du registre acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"


def test_a_missing_document_license_uses_the_source_registry():
    knowledge, document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, item, document)
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    stored_document = knowledge.library.documents[document["document_id"]]
    source = knowledge.governance.sources["crossref"]
    source["key_ref"] = "EXEMPLE_CLE"
    source["rate_limit_note"] = "CC BY 4.0"
    before = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    html = render_review_html(knowledge, actor="validation")
    assert " — licence " not in html
    assert "EXEMPLE_CLE" not in html
    assert "CC BY" not in html
    source["license_class"] = "public_protege"
    after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert after != before
    assert " — licence public_protege" in render_review_html(knowledge, actor="validation")
    source["license_class"] = "public 2"
    try:
        render_review_html(knowledge, actor="validation")
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "chiffre" in error.cause
    else:
        raise AssertionError("licence chiffrée affichée")
    source["license_class"] = "public_protege"
    stored_document["license_class"] = "restreint"
    spanned = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert spanned != after
    html = render_review_html(knowledge, actor="validation")
    assert " — licence restreint" in html
    assert "public_protege" not in html
    assert "EXEMPLE_CLE" not in html
    assert "CC BY" not in html
    assert spanned in html
    cited = render_citations(knowledge, [item["canonical_key"]], actor="response")
    assert " — licence restreint" in cited["html"]
    assert "EXEMPLE_CLE" not in cited["html"]
    try:
        decide_matching_packet(
            knowledge,
            item["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans la licence du registre acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"


def test_unverified_file_numbers_are_in_the_digest_and_off_the_screen():
    knowledge, document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, item, document)
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    version = knowledge.library.versions[document["current_version_id"]]
    before = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert " — chiffres du fichier non vérifiés" not in render_review_html(knowledge, actor="validation")
    version["unverified_numerics"] = ["zz"]
    after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert after != before
    html = render_review_html(knowledge, actor="validation")
    assert " — chiffres du fichier non vérifiés" in html
    assert "zz" not in html
    version["unverified_numerics"] = ["yy"]
    spanned = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert spanned != after
    html = render_review_html(knowledge, actor="validation")
    assert " — chiffres du fichier non vérifiés" in html
    assert "yy" not in html
    assert "zz" not in html
    assert spanned in html
    cited = render_citations(knowledge, [item["canonical_key"]], actor="response")
    assert " — chiffres du fichier non vérifiés" in cited["html"]
    assert "yy" not in cited["html"]
    version["unverified_numerics"] = []
    assert packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation")) == before
    version["unverified_numerics"] = ["yy"]
    try:
        decide_matching_packet(
            knowledge,
            item["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans les chiffres non vérifiés acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"


def test_a_document_table_is_in_the_digest_and_its_cells_stay_off_screen():
    knowledge, document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, item, document)
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    version_id = document["current_version_id"]
    before = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert " — tableau" not in render_review_html(knowledge, actor="validation")
    stored = knowledge.library.add_table(
        version_id,
        actor="source_adapter",
        table={
            "caption": "Lecture",
            "columns": [{"name": "poste", "unit": "texte"}],
            "rows": [["zz"]],
            "units": {"poste": "texte"},
            "page": 4,
        },
        position=1,
    )
    after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert after != before
    html = render_review_html(knowledge, actor="validation")
    assert " — tableau « Lecture » page 4" in html
    assert "zz" not in html
    knowledge.library.tables[stored["table_id"]]["rows"] = [["yy"]]
    spanned = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert spanned != after
    html = render_review_html(knowledge, actor="validation")
    assert "yy" not in html
    assert "zz" not in html
    knowledge.library.tables[stored["table_id"]]["caption"] = "Lecture 2"
    try:
        render_review_html(knowledge, actor="validation")
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "chiffre" in error.cause
    else:
        raise AssertionError("légende chiffrée affichée")
    knowledge.library.tables[stored["table_id"]]["caption"] = "Offre"
    knowledge.library.tables[stored["table_id"]]["verified"] = True
    checked = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert checked != spanned
    html = render_review_html(knowledge, actor="validation")
    assert " — tableau « Offre » page 4 vérifié" in html
    assert "yy" not in html
    assert checked in html
    cited = render_citations(knowledge, [item["canonical_key"]], actor="response")
    assert " — tableau « Offre » page 4 vérifié" in cited["html"]
    assert "yy" not in cited["html"]
    try:
        decide_matching_packet(
            knowledge,
            item["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans le tableau acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"


def test_current_version_tables_enter_the_digest_when_they_differ():
    knowledge, document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, item, document)
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    cited = knowledge.library.add_table(
        document["current_version_id"],
        actor="source_adapter",
        table={
            "caption": "Lecture",
            "columns": [{"name": "poste", "unit": "texte"}],
            "rows": [["zz"]],
            "units": {"poste": "texte"},
            "page": 4,
        },
        position=1,
    )
    knowledge.library.add_document_version(
        document["document_id"],
        actor="source_adapter",
        version_label="v2",
        published_on=date(2026, 6, 1),
    )
    newer = knowledge.library.documents[document["document_id"]]["current_version_id"]
    knowledge.library.documents[document["document_id"]]["current_version_id"] = document["current_version_id"]
    assert "tableau courant" not in render_review_html(knowledge, actor="validation")
    knowledge.library.documents[document["document_id"]]["current_version_id"] = newer
    before = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert "tableau courant" not in render_review_html(knowledge, actor="validation")
    table = knowledge.library.add_table(
        newer,
        actor="source_adapter",
        table={
            "caption": "Offre",
            "columns": [{"name": "poste", "unit": "texte"}],
            "rows": [["yy"]],
            "units": {"poste": "texte"},
            "page": 5,
        },
        position=1,
    )
    after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert after != before
    html = render_review_html(knowledge, actor="validation")
    assert " — tableau courant « Offre » page 5 position 1 — extraction du tableau manuel — confiance du tableau 1" in html
    assert "yy" not in html
    assert "zz" not in html
    assert table["table_id"] not in html
    assert f"{document['document_id']}-v2" not in html
    assert after in html
    cited_html = render_citations(knowledge, [item["canonical_key"]], actor="response")
    assert " — tableau courant « Offre » page 5 position 1 — extraction du tableau manuel — confiance du tableau 1" in cited_html["html"]
    assert "yy" not in cited_html["html"]
    knowledge.library.tables[table["table_id"]]["rows"] = [["ww"]]
    changed = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert changed != after
    html = render_review_html(knowledge, actor="validation")
    assert "ww" not in html
    assert "yy" not in html
    knowledge.library.tables[table["table_id"]]["caption"] = "Offre 2"
    try:
        render_review_html(knowledge, actor="validation")
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "chiffre" in error.cause
    else:
        raise AssertionError("légende courante chiffrée affichée")
    stored = knowledge.library.tables[table["table_id"]]
    for key in ("caption", "page", "columns", "rows", "units", "verified", "extraction_method", "extraction_confidence"):
        stored[key] = cited[key]
    assert packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation")) == before
    stored["rows"] = [["yy"]]
    try:
        decide_matching_packet(
            knowledge,
            item["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans les tableaux courants acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"


def test_a_table_position_is_part_of_the_packet_digest():
    knowledge, document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, item, document)
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    table = knowledge.library.add_table(
        document["current_version_id"],
        actor="source_adapter",
        table={
            "caption": "Lecture",
            "columns": [{"name": "poste", "unit": "texte"}],
            "rows": [["zz"]],
            "units": {"poste": "texte"},
            "page": 4,
        },
        position=1,
    )
    stored = knowledge.library.tables[table["table_id"]]
    before = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    html = render_review_html(knowledge, actor="validation")
    assert " position 1" in html
    assert "zz" not in html
    assert table["table_id"] not in html
    stored["position"] = 0
    cleared = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert cleared != before
    assert " position " not in render_review_html(knowledge, actor="validation")
    stored["position"] = 2
    after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert after != cleared
    assert after != before
    html = render_review_html(knowledge, actor="validation")
    assert " position 2" in html
    assert "zz" not in html
    assert after in html
    cited = render_citations(knowledge, [item["canonical_key"]], actor="response")
    assert " position 2" in cited["html"]
    assert "zz" not in cited["html"]
    stored["position"] = 1
    assert packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation")) == before
    stored["position"] = 2
    try:
        decide_matching_packet(
            knowledge,
            item["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans la position du tableau acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"


def test_a_table_extraction_method_is_part_of_the_packet_digest():
    knowledge, document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, item, document)
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    stored = knowledge.library.add_table(
        document["current_version_id"],
        actor="source_adapter",
        table={
            "caption": "Lecture",
            "columns": [{"name": "poste", "unit": "texte"}],
            "rows": [["zz"]],
            "units": {"poste": "texte"},
            "page": 4,
        },
        position=1,
    )
    same = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    html = render_review_html(knowledge, actor="validation")
    assert " — extraction du tableau manuel" in html
    assert "zz" not in html
    knowledge.library.tables[stored["table_id"]]["extraction_method"] = "ocr"
    after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert after != same
    html = render_review_html(knowledge, actor="validation")
    assert " — extraction du tableau ocr" in html
    assert "zz" not in html
    assert after in html
    cited = render_citations(knowledge, [item["canonical_key"]], actor="response")
    assert " — extraction du tableau ocr" in cited["html"]
    assert "zz" not in cited["html"]
    knowledge.library.tables[stored["table_id"]]["extraction_method"] = "ocr 2"
    try:
        render_review_html(knowledge, actor="validation")
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "chiffre" in error.cause
    else:
        raise AssertionError("extraction de tableau chiffrée affichée")
    knowledge.library.tables[stored["table_id"]]["extraction_method"] = None
    assert packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation")) != after
    assert " — extraction du tableau " not in render_review_html(knowledge, actor="validation")
    knowledge.library.tables[stored["table_id"]]["extraction_method"] = "manuel"
    assert packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation")) == same
    knowledge.library.tables[stored["table_id"]]["extraction_method"] = "ocr"
    try:
        decide_matching_packet(
            knowledge,
            item["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=same,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans l'extraction du tableau acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"


def test_a_table_extraction_confidence_is_part_of_the_packet_digest():
    knowledge, document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, item, document)
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    stored = knowledge.library.add_table(
        document["current_version_id"],
        actor="source_adapter",
        table={
            "caption": "Lecture",
            "columns": [{"name": "poste", "unit": "texte"}],
            "rows": [["zz"]],
            "units": {"poste": "texte"},
            "page": 4,
        },
        position=1,
    )
    same = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    html = render_review_html(knowledge, actor="validation")
    assert " — confiance du tableau 1" in html
    assert "zz" not in html
    knowledge.library.tables[stored["table_id"]]["extraction_confidence"] = Decimal("0.5")
    after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert after != same
    html = render_review_html(knowledge, actor="validation")
    assert " — confiance du tableau 0.5" in html
    assert "zz" not in html
    assert after in html
    cited = render_citations(knowledge, [item["canonical_key"]], actor="response")
    assert " — confiance du tableau 0.5" in cited["html"]
    assert "zz" not in cited["html"]
    knowledge.library.tables[stored["table_id"]]["extraction_confidence"] = True
    cleared = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert cleared != after
    assert " — confiance du tableau " not in render_review_html(knowledge, actor="validation")
    knowledge.library.tables[stored["table_id"]]["extraction_confidence"] = Decimal("1")
    assert packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation")) == same
    knowledge.library.tables[stored["table_id"]]["extraction_confidence"] = Decimal("0.5")
    try:
        decide_matching_packet(
            knowledge,
            item["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=same,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans la confiance du tableau acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"


def test_divergent_table_units_enter_the_digest_and_stay_off_screen():
    knowledge, document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, item, document)
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    stored = knowledge.library.add_table(
        document["current_version_id"],
        actor="source_adapter",
        table={
            "caption": "Lecture",
            "columns": [{"name": "poste", "unit": "texte"}],
            "rows": [["zz"]],
            "units": {"poste": "texte"},
            "page": 4,
        },
        position=1,
    )
    same = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert " — unités du tableau différentes" not in render_review_html(knowledge, actor="validation")
    knowledge.library.tables[stored["table_id"]]["units"] = {"poste": "yy"}
    after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert after != same
    html = render_review_html(knowledge, actor="validation")
    assert " — unités du tableau différentes" in html
    assert "yy" not in html
    assert "zz" not in html
    assert after in html
    cited = render_citations(knowledge, [item["canonical_key"]], actor="response")
    assert " — unités du tableau différentes" in cited["html"]
    assert "yy" not in cited["html"]
    knowledge.library.tables[stored["table_id"]]["units"] = {"poste": "xx"}
    spanned = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert spanned != after
    html = render_review_html(knowledge, actor="validation")
    assert "xx" not in html
    assert "yy" not in html
    knowledge.library.tables[stored["table_id"]]["units"] = {"poste": "texte"}
    assert packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation")) == same
    knowledge.library.tables[stored["table_id"]]["units"] = {"poste": "yy"}
    try:
        decide_matching_packet(
            knowledge,
            item["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=same,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans les unités écartées acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"


def test_passages_of_a_cited_document_enter_the_digest_without_their_text():
    knowledge, document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, item, document)
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    before = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert " — passage " not in render_review_html(knowledge, actor="validation")
    passage = knowledge.library.add_passage(
        document["current_version_id"],
        actor="source_adapter",
        text="Note de lecture.",
        section_path="elasticite",
        page_from=3,
        position=1,
        is_excerpt=True,
    )
    after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert after != before
    digest = hashlib.sha256("Note de lecture.".encode("utf-8")).hexdigest()
    html = render_review_html(knowledge, actor="validation")
    assert f" — passage « elasticite » page 3 position 1 extrait empreinte {digest}" in html
    assert "Note de lecture." not in html
    assert passage["passage_id"] not in html
    assert after in html
    cited = render_citations(knowledge, [item["canonical_key"]], actor="response")
    assert f" — passage « elasticite » page 3 position 1 extrait empreinte {digest}" in cited["html"]
    assert "Note de lecture." not in cited["html"]
    knowledge.library.passages[passage["passage_id"]]["text"] = "Autre lecture."
    spanned = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert spanned != after
    html = render_review_html(knowledge, actor="validation")
    assert "Autre lecture." not in html
    assert "Note de lecture." not in html
    knowledge.library.passages[passage["passage_id"]]["section_path"] = "Prix %"
    titled = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert titled != spanned
    html = render_review_html(knowledge, actor="validation")
    assert "titre non affiché" in html
    assert "%" not in html
    assert "Prix" not in html
    try:
        decide_matching_packet(
            knowledge,
            item["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans les passages acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"


def test_current_version_passages_enter_the_digest_when_they_differ():
    knowledge, document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, item, document)
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    cited = knowledge.library.add_passage(
        document["current_version_id"],
        actor="source_adapter",
        text="Note de lecture.",
        section_path="elasticite",
        page_from=3,
        position=1,
        is_excerpt=True,
    )
    knowledge.library.add_document_version(
        document["document_id"],
        actor="source_adapter",
        version_label="v2",
        published_on=date(2026, 6, 1),
    )
    newer = knowledge.library.documents[document["document_id"]]["current_version_id"]
    knowledge.library.documents[document["document_id"]]["current_version_id"] = document["current_version_id"]
    assert "passage courant" not in render_review_html(knowledge, actor="validation")
    knowledge.library.documents[document["document_id"]]["current_version_id"] = newer
    before = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert "passage courant" not in render_review_html(knowledge, actor="validation")
    passage = knowledge.library.add_passage(
        newer,
        actor="source_adapter",
        text="Lecture suivante.",
        section_path="offre",
        page_from=4,
        position=1,
        is_excerpt=True,
    )
    after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert after != before
    digest = hashlib.sha256("Lecture suivante.".encode("utf-8")).hexdigest()
    html = render_review_html(knowledge, actor="validation")
    assert f" — passage courant « offre » page 4 position 1 extrait empreinte {digest}" in html
    assert "Lecture suivante." not in html
    assert "Note de lecture." not in html
    assert passage["passage_id"] not in html
    assert f"{document['document_id']}-v2" not in html
    assert after in html
    cited_html = render_citations(knowledge, [item["canonical_key"]], actor="response")
    assert f" — passage courant « offre » page 4 position 1 extrait empreinte {digest}" in cited_html["html"]
    assert "Lecture suivante." not in cited_html["html"]
    knowledge.library.passages[passage["passage_id"]]["text"] = "Autre lecture."
    changed = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert changed != after
    html = render_review_html(knowledge, actor="validation")
    assert "Autre lecture." not in html
    knowledge.library.passages[passage["passage_id"]]["section_path"] = "Prix %"
    titled = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert titled != changed
    html = render_review_html(knowledge, actor="validation")
    assert "passage courant titre non affiché" in html
    assert "%" not in html
    assert "Prix" not in html
    stored = knowledge.library.passages[passage["passage_id"]]
    stored["text"] = cited["text"]
    stored["section_path"] = cited["section_path"]
    stored["page_from"] = cited["page_from"]
    stored["page_to"] = cited["page_to"]
    stored["position"] = cited["position"]
    stored["is_excerpt"] = cited["is_excerpt"]
    assert packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation")) == before
    stored["text"] = "Autre lecture."
    try:
        decide_matching_packet(
            knowledge,
            item["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans les passages courants acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"


def test_an_extracted_text_hash_is_part_of_the_packet_digest():
    knowledge, document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, item, document)
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    version = knowledge.library.versions[document["current_version_id"]]
    before = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert " — empreinte du texte " not in render_review_html(knowledge, actor="validation")
    version["text"] = "Lecture seule."
    after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert after != before
    html = render_review_html(knowledge, actor="validation")
    digest = hashlib.sha256("Lecture seule.".encode("utf-8")).hexdigest()
    assert f" — empreinte du texte {digest}" in html
    assert "Lecture seule." not in html
    version["text"] = "Autre lecture."
    spanned = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert spanned != after
    html = render_review_html(knowledge, actor="validation")
    other = hashlib.sha256("Autre lecture.".encode("utf-8")).hexdigest()
    assert f" — empreinte du texte {other}" in html
    assert "Autre lecture." not in html
    assert "Lecture seule." not in html
    assert spanned in html
    cited = render_citations(knowledge, [item["canonical_key"]], actor="response")
    assert f" — empreinte du texte {other}" in cited["html"]
    assert "Autre lecture." not in cited["html"]
    version["text"] = ""
    assert packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation")) == before
    version["text"] = "Autre lecture."
    try:
        decide_matching_packet(
            knowledge,
            item["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans le texte extrait acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"


def test_a_document_first_publication_date_enters_the_digest_when_it_differs():
    knowledge, document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, item, document)
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    before = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    html = render_review_html(knowledge, actor="validation")
    assert " — première publication le " not in html
    assert " — publié le 2026-01-15" in html
    knowledge.library.documents[document["document_id"]]["published_on"] = "2024-03-01"
    after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert after != before
    html = render_review_html(knowledge, actor="validation")
    assert " — première publication le 2024-03-01" in html
    assert " — publié le 2026-01-15" in html
    assert after in html
    cited = render_citations(knowledge, [item["canonical_key"]], actor="response")
    assert " — première publication le 2024-03-01" in cited["html"]
    knowledge.library.documents[document["document_id"]]["published_on"] = "2026-01-15"
    assert packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation")) == before
    knowledge.library.documents[document["document_id"]]["published_on"] = "2024-03-01"
    try:
        decide_matching_packet(
            knowledge,
            item["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans la première publication acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"


def test_a_document_first_collection_enters_the_digest_when_it_differs():
    knowledge, document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, item, document)
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    before = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    html = render_review_html(knowledge, actor="validation")
    assert " — première collecte le " not in html
    assert " — collecté le 2026-11-17T22:00:00+0100" in html
    knowledge.library.documents[document["document_id"]]["collected_on"] = "2026-11-17T20:00:00Z"
    after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert after != before
    html = render_review_html(knowledge, actor="validation")
    assert " — première collecte le 2026-11-17T21:00:00+0100" in html
    assert "2026-11-17T20:00:00Z" not in html
    assert " — collecté le 2026-11-17T22:00:00+0100" in html
    assert after in html
    cited = render_citations(knowledge, [item["canonical_key"]], actor="response")
    assert " — première collecte le 2026-11-17T21:00:00+0100" in cited["html"]
    assert "2026-11-17T20:00:00Z" not in cited["html"]
    knowledge.library.documents[document["document_id"]]["collected_on"] = "2026-11-17T21:00:00Z"
    assert packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation")) == before
    knowledge.library.documents[document["document_id"]]["collected_on"] = "2026-11-17T20:00:00Z"
    try:
        decide_matching_packet(
            knowledge,
            item["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans la première collecte acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"


def test_a_version_text_flag_enters_the_digest_when_it_differs():
    knowledge, document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, item, document)
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    stored = knowledge.library.documents[document["document_id"]]
    version = knowledge.library.versions[document["current_version_id"]]
    stored["text_stored"] = True
    version["text_stored"] = True
    before = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    html = render_review_html(knowledge, actor="validation")
    assert "texte de la version" not in html
    assert "texte du document non stocké" not in html
    version["text_stored"] = False
    after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert after != before
    html = render_review_html(knowledge, actor="validation")
    assert " — texte de la version non stocké" in html
    assert "texte du document non stocké" not in html
    assert after in html
    cited = render_citations(knowledge, [item["canonical_key"]], actor="response")
    assert " — texte de la version non stocké" in cited["html"]
    version["text_stored"] = True
    assert packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation")) == before
    version["text_stored"] = False
    try:
        decide_matching_packet(
            knowledge,
            item["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans le texte de la version acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"


def test_a_newer_document_version_enters_the_digest():
    knowledge, document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, item, document)
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    before = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    html = render_review_html(knowledge, actor="validation")
    assert " — version courante " not in html
    assert " — version du document v1" in html
    knowledge.library.add_document_version(
        document["document_id"],
        actor="source_adapter",
        version_label="v2",
        published_on=date(2026, 6, 1),
    )
    after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert after != before
    html = render_review_html(knowledge, actor="validation")
    assert " — version courante v2" in html
    assert " — version du document v1" in html
    assert f"{document['document_id']}-v2" not in html
    assert after in html
    cited = render_citations(knowledge, [item["canonical_key"]], actor="response")
    assert " — version courante v2" in cited["html"]
    assert f"{document['document_id']}-v2" not in cited["html"]
    newer = knowledge.library.documents[document["document_id"]]["current_version_id"]
    knowledge.library.documents[document["document_id"]]["current_version_id"] = document["current_version_id"]
    assert packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation")) == before
    knowledge.library.documents[document["document_id"]]["current_version_id"] = newer
    try:
        decide_matching_packet(
            knowledge,
            item["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans la version courante acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"


def test_the_current_version_publication_date_enters_the_digest_when_it_differs():
    knowledge, document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, item, document)
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    before = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert " — publication courante le " not in render_review_html(knowledge, actor="validation")
    knowledge.library.add_document_version(
        document["document_id"],
        actor="source_adapter",
        version_label="v2",
        published_on=date(2026, 6, 1),
    )
    current_id = knowledge.library.documents[document["document_id"]]["current_version_id"]
    after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert after != before
    html = render_review_html(knowledge, actor="validation")
    assert " — publication courante le 2026-06-01" in html
    assert " — publié le 2026-01-15" in html
    assert " — version courante v2" in html
    assert f"{document['document_id']}-v2" not in html
    assert after in html
    cited = render_citations(knowledge, [item["canonical_key"]], actor="response")
    assert " — publication courante le 2026-06-01" in cited["html"]
    knowledge.library.versions[current_id]["published_on"] = "2026-01-15"
    same_day = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert same_day != after
    assert " — publication courante le " not in render_review_html(knowledge, actor="validation")
    knowledge.library.versions[current_id]["published_on"] = "2026-06-01"
    try:
        decide_matching_packet(
            knowledge,
            item["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans la publication courante acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"


def test_the_current_version_collection_enters_the_digest_when_it_differs():
    knowledge, document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, item, document)
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    knowledge.library.add_document_version(
        document["document_id"],
        actor="source_adapter",
        version_label="v2",
        published_on=date(2026, 6, 1),
    )
    current_id = knowledge.library.documents[document["document_id"]]["current_version_id"]
    same = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert " — collecte courante le " not in render_review_html(knowledge, actor="validation")
    knowledge.library.versions[current_id]["collected_on"] = "2026-11-17T20:00:00Z"
    after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert after != same
    html = render_review_html(knowledge, actor="validation")
    assert " — collecte courante le 2026-11-17T21:00:00+0100" in html
    assert "2026-11-17T20:00:00Z" not in html
    assert " — collecté le 2026-11-17T22:00:00+0100" in html
    assert after in html
    cited = render_citations(knowledge, [item["canonical_key"]], actor="response")
    assert " — collecte courante le 2026-11-17T21:00:00+0100" in cited["html"]
    assert "2026-11-17T20:00:00Z" not in cited["html"]
    knowledge.library.versions[current_id]["collected_on"] = "2026-11-17T21:00:00Z"
    assert packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation")) == same
    knowledge.library.versions[current_id]["collected_on"] = "2026-11-17T20:00:00Z"
    try:
        decide_matching_packet(
            knowledge,
            item["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=same,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans la collecte courante acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"


def test_the_current_version_file_hash_enters_the_digest_when_it_differs():
    knowledge, document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, item, document)
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    knowledge.library.add_document_version(
        document["document_id"],
        actor="source_adapter",
        version_label="v2",
        published_on=date(2026, 6, 1),
    )
    current_id = knowledge.library.documents[document["document_id"]]["current_version_id"]
    same = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert " — empreinte courante du fichier " not in render_review_html(knowledge, actor="validation")
    first = "aa" * 32
    second = "bb" * 32
    knowledge.library.versions[current_id]["content_hash"] = first
    after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert after != same
    html = render_review_html(knowledge, actor="validation")
    assert f" — empreinte courante du fichier {first}" in html
    assert f"{document['document_id']}-v2" not in html
    assert after in html
    cited = render_citations(knowledge, [item["canonical_key"]], actor="response")
    assert f" — empreinte courante du fichier {first}" in cited["html"]
    knowledge.library.versions[current_id]["content_hash"] = second
    spanned = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert spanned != after
    assert f" — empreinte courante du fichier {second}" in render_review_html(knowledge, actor="validation")
    knowledge.library.versions[current_id]["content_hash"] = None
    assert packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation")) == same
    knowledge.library.versions[current_id]["content_hash"] = first
    try:
        decide_matching_packet(
            knowledge,
            item["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=same,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans le fichier courant acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"


def test_the_current_version_text_hash_enters_the_digest_when_it_differs():
    knowledge, document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, item, document)
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    knowledge.library.add_document_version(
        document["document_id"],
        actor="source_adapter",
        version_label="v2",
        published_on=date(2026, 6, 1),
    )
    current_id = knowledge.library.documents[document["document_id"]]["current_version_id"]
    same = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert " — empreinte courante du texte " not in render_review_html(knowledge, actor="validation")
    knowledge.library.versions[current_id]["text"] = "Lecture seule."
    after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert after != same
    first = hashlib.sha256("Lecture seule.".encode("utf-8")).hexdigest()
    html = render_review_html(knowledge, actor="validation")
    assert f" — empreinte courante du texte {first}" in html
    assert "Lecture seule." not in html
    assert f"{document['document_id']}-v2" not in html
    assert after in html
    cited = render_citations(knowledge, [item["canonical_key"]], actor="response")
    assert f" — empreinte courante du texte {first}" in cited["html"]
    assert "Lecture seule." not in cited["html"]
    knowledge.library.versions[current_id]["text"] = "Autre lecture."
    spanned = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert spanned != after
    second = hashlib.sha256("Autre lecture.".encode("utf-8")).hexdigest()
    html = render_review_html(knowledge, actor="validation")
    assert f" — empreinte courante du texte {second}" in html
    assert "Autre lecture." not in html
    assert "Lecture seule." not in html
    knowledge.library.versions[current_id]["text"] = ""
    assert packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation")) == same
    knowledge.library.versions[current_id]["text"] = "Lecture seule."
    try:
        decide_matching_packet(
            knowledge,
            item["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=same,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans le texte courant acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"


def test_the_current_version_extraction_enters_the_digest_when_it_differs():
    knowledge, document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, item, document)
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    knowledge.library.add_document_version(
        document["document_id"],
        actor="source_adapter",
        version_label="v2",
        published_on=date(2026, 6, 1),
    )
    current_id = knowledge.library.documents[document["document_id"]]["current_version_id"]
    same = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert " — extraction courante " not in render_review_html(knowledge, actor="validation")
    knowledge.library.versions[current_id]["extraction_method"] = "ocr"
    after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert after != same
    html = render_review_html(knowledge, actor="validation")
    assert " — extraction courante ocr" in html
    assert f"{document['document_id']}-v2" not in html
    assert after in html
    cited = render_citations(knowledge, [item["canonical_key"]], actor="response")
    assert " — extraction courante ocr" in cited["html"]
    knowledge.library.versions[current_id]["extraction_method"] = "ocr 2"
    try:
        render_review_html(knowledge, actor="validation")
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "chiffre" in error.cause
    else:
        raise AssertionError("extraction courante chiffrée affichée")
    knowledge.library.versions[current_id]["extraction_method"] = "texte_natif"
    spanned = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert spanned != after
    assert " — extraction courante texte_natif" in render_review_html(knowledge, actor="validation")
    knowledge.library.versions[current_id]["extraction_method"] = None
    assert packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation")) == same
    knowledge.library.versions[current_id]["extraction_method"] = "ocr"
    try:
        decide_matching_packet(
            knowledge,
            item["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=same,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans l'extraction courante acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"


def test_the_current_version_confidence_enters_the_digest_when_it_differs():
    knowledge, document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, item, document)
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    knowledge.library.add_document_version(
        document["document_id"],
        actor="source_adapter",
        version_label="v2",
        published_on=date(2026, 6, 1),
    )
    current_id = knowledge.library.documents[document["document_id"]]["current_version_id"]
    same = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert " — confiance courante " not in render_review_html(knowledge, actor="validation")
    knowledge.library.versions[current_id]["extraction_confidence"] = Decimal("1")
    after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert after != same
    html = render_review_html(knowledge, actor="validation")
    assert " — confiance courante 1" in html
    assert f"{document['document_id']}-v2" not in html
    assert after in html
    cited = render_citations(knowledge, [item["canonical_key"]], actor="response")
    assert " — confiance courante 1" in cited["html"]
    knowledge.library.versions[current_id]["extraction_confidence"] = Decimal("0.5")
    spanned = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert spanned != after
    assert " — confiance courante 0.5" in render_review_html(knowledge, actor="validation")
    knowledge.library.versions[current_id]["extraction_confidence"] = True
    assert packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation")) == same
    knowledge.library.versions[current_id]["extraction_confidence"] = Decimal("1")
    try:
        decide_matching_packet(
            knowledge,
            item["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=same,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans la confiance courante acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"


def test_the_current_version_bibliography_enters_the_digest_when_it_differs():
    knowledge, document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, item, document)
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    knowledge.library.add_document_version(
        document["document_id"],
        actor="source_adapter",
        version_label="v2",
        published_on=date(2026, 6, 1),
    )
    current_id = knowledge.library.documents[document["document_id"]]["current_version_id"]
    same = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert " — bibliographie courante " not in render_review_html(knowledge, actor="validation")
    knowledge.library.versions[current_id]["references"] = ["Manuel Eurostat.", "Edition 2024."]
    after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert after != same
    html = render_review_html(knowledge, actor="validation")
    assert " — bibliographie courante « Manuel Eurostat. » ; « Edition 2024. »" in html
    assert f"{document['document_id']}-v2" not in html
    assert after in html
    cited = render_citations(knowledge, [item["canonical_key"]], actor="response")
    assert " — bibliographie courante « Manuel Eurostat. » ; « Edition 2024. »" in cited["html"]
    knowledge.library.versions[current_id]["references"] = ["Manuel Eurostat."]
    spanned = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert spanned != after
    assert " — bibliographie courante « Manuel Eurostat. »" in render_review_html(knowledge, actor="validation")
    assert "Edition 2024." not in render_review_html(knowledge, actor="validation")
    knowledge.library.versions[current_id]["references"] = []
    assert packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation")) == same
    knowledge.library.versions[current_id]["references"] = ["Manuel Eurostat.", "Edition 2024."]
    try:
        decide_matching_packet(
            knowledge,
            item["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=same,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans la bibliographie courante acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"


def test_the_current_version_text_flag_enters_the_digest_when_it_differs():
    knowledge, document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, item, document)
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    knowledge.library.add_document_version(
        document["document_id"],
        actor="source_adapter",
        version_label="v2",
        published_on=date(2026, 6, 1),
    )
    current_id = knowledge.library.documents[document["document_id"]]["current_version_id"]
    cited_id = document["current_version_id"]
    same = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert "texte de la version courante" not in render_review_html(knowledge, actor="validation")
    knowledge.library.versions[current_id]["text_stored"] = True
    after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert after != same
    html = render_review_html(knowledge, actor="validation")
    assert " — texte de la version courante stocké" in html
    assert " — texte de la version stocké" not in html
    assert f"{document['document_id']}-v2" not in html
    assert after in html
    cited = render_citations(knowledge, [item["canonical_key"]], actor="response")
    assert " — texte de la version courante stocké" in cited["html"]
    knowledge.library.documents[document["document_id"]]["text_stored"] = True
    knowledge.library.versions[cited_id]["text_stored"] = True
    knowledge.library.versions[current_id]["text_stored"] = False
    withheld = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert withheld != after
    html = render_review_html(knowledge, actor="validation")
    assert " — texte de la version courante non stocké" in html
    assert " — texte de la version non stocké" not in html
    knowledge.library.versions[current_id]["text_stored"] = True
    assert packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation")) != withheld
    knowledge.library.documents[document["document_id"]]["text_stored"] = False
    knowledge.library.versions[cited_id]["text_stored"] = False
    knowledge.library.versions[current_id]["text_stored"] = False
    assert packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation")) == same
    knowledge.library.versions[current_id]["text_stored"] = True
    try:
        decide_matching_packet(
            knowledge,
            item["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=same,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans le texte courant de la version acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"


def test_a_passage_language_enters_the_digest_when_it_differs():
    knowledge, document = _world()
    passage = knowledge.library.add_passage(
        document["current_version_id"],
        actor="source_adapter",
        text="Note de lecture sur la demande.",
        section_path="elasticite",
        position=1,
    )
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    knowledge.attach_evidence(
        item["canonical_key"],
        actor="investigation",
        evidence_kind="passage",
        target_id=passage["passage_id"],
        role="contexte",
    )
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    before = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    html = render_review_html(knowledge, actor="validation")
    assert " — langue du passage " not in html
    assert " — langue du document en" in html
    knowledge.library.passages[passage["passage_id"]]["language"] = "fr"
    after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert after != before
    html = render_review_html(knowledge, actor="validation")
    assert " — langue du passage fr" in html
    assert " — langue du document en" in html
    assert after in html
    cited = render_citations(knowledge, [item["canonical_key"]], actor="response")
    assert " — langue du passage fr" in cited["html"]
    knowledge.library.passages[passage["passage_id"]]["language"] = "fr 2"
    try:
        render_review_html(knowledge, actor="validation")
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "chiffre" in error.cause
    else:
        raise AssertionError("langue de passage chiffrée affichée")
    knowledge.library.passages[passage["passage_id"]]["language"] = "de"
    spanned = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert spanned != after
    assert " — langue du passage de" in render_review_html(knowledge, actor="validation")
    knowledge.library.passages[passage["passage_id"]]["language"] = "en"
    assert packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation")) == before
    knowledge.library.passages[passage["passage_id"]]["language"] = "fr"
    try:
        decide_matching_packet(
            knowledge,
            item["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans la langue du passage acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"


def test_a_document_passage_language_enters_the_digest_when_it_differs():
    knowledge, document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, item, document)
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    passage = knowledge.library.add_passage(
        document["current_version_id"],
        actor="source_adapter",
        text="Note de lecture.",
        section_path="elasticite",
        page_from=3,
        position=1,
        is_excerpt=True,
    )
    before = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    html = render_review_html(knowledge, actor="validation")
    assert " — langue du passage " not in html
    assert " — langue du document en" in html
    assert "Note de lecture." not in html
    knowledge.library.passages[passage["passage_id"]]["language"] = "en"
    assert packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation")) == before
    knowledge.library.passages[passage["passage_id"]]["language"] = "fr"
    after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert after != before
    html = render_review_html(knowledge, actor="validation")
    assert " — langue du passage fr" in html
    assert " — langue du document en" in html
    assert "Note de lecture." not in html
    assert after in html
    cited = render_citations(knowledge, [item["canonical_key"]], actor="response")
    assert " — langue du passage fr" in cited["html"]
    assert "Note de lecture." not in cited["html"]
    knowledge.library.passages[passage["passage_id"]]["language"] = "fr 2"
    try:
        render_review_html(knowledge, actor="validation")
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "chiffre" in error.cause
    else:
        raise AssertionError("langue de passage de document chiffrée affichée")
    knowledge.library.passages[passage["passage_id"]]["language"] = "de"
    spanned = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert spanned != after
    assert " — langue du passage de" in render_review_html(knowledge, actor="validation")
    knowledge.library.passages[passage["passage_id"]]["language"] = "en"
    assert packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation")) == before
    knowledge.library.passages[passage["passage_id"]]["language"] = "fr"
    try:
        decide_matching_packet(
            knowledge,
            item["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans la langue du passage de document acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"


def test_current_authors_enter_the_digest_when_they_differ():
    knowledge, document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, item, document)
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    stored = knowledge.library.documents[document["document_id"]]
    before = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert "auteurs courants" not in render_review_html(knowledge, actor="validation")
    stored["authors"] = ["Ada"]
    evidence = next(row for row in knowledge.evidence.values() if row["item_id"] == item["item_id"])
    evidence["authors"] = ["Ada"]
    same = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert same != before
    assert "auteurs courants" not in render_review_html(knowledge, actor="validation")
    stored["authors"] = ["Ada", "Blaise"]
    after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert after != same
    html = render_review_html(knowledge, actor="validation")
    assert " — auteurs courants « Ada » ; « Blaise »" in html
    assert after in html
    cited = render_citations(knowledge, [item["canonical_key"]], actor="response")
    assert " — auteurs courants « Ada » ; « Blaise »" in cited["html"]
    stored["authors"] = ["Ada 2"]
    try:
        render_review_html(knowledge, actor="validation")
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "chiffre" in error.cause
    else:
        raise AssertionError("auteur courant chiffré affiché")
    stored["authors"] = ["Ada"]
    assert packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation")) == same
    stored["authors"] = ["Blaise"]
    try:
        decide_matching_packet(
            knowledge,
            item["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=same,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans les auteurs courants acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"


def test_the_current_source_enters_the_digest_when_it_differs():
    knowledge, document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, item, document)
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    stored = knowledge.library.documents[document["document_id"]]
    before = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert "source courante" not in render_review_html(knowledge, actor="validation")
    stored["source_id"] = "crossref"
    assert packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation")) == before
    stored["source_id"] = "eurostat"
    after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert after != before
    html = render_review_html(knowledge, actor="validation")
    assert " — source courante eurostat" in html
    assert after in html
    cited = render_citations(knowledge, [item["canonical_key"]], actor="response")
    assert " — source courante eurostat" in cited["html"]
    stored["source_id"] = "src2"
    spanned = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert spanned != after
    html = render_review_html(knowledge, actor="validation")
    assert " — source courante src2" in html
    stored["source_id"] = "crossref"
    assert packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation")) == before
    stored["source_id"] = "eurostat"
    try:
        decide_matching_packet(
            knowledge,
            item["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans la source courante acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"


def test_the_current_series_source_enters_the_digest_when_it_differs():
    governance = Governance(Clock(datetime(2026, 11, 17, 21, 0, tzinfo=timezone.utc)))
    register_institutional_sources(governance)
    source = SourceData(governance)
    knowledge = CoreKnowledge(governance, source_data=source)
    snapshot = source.ingest(
        actor="source_data",
        source_id="eurostat",
        series_ref="prc_hicp_minr/M/I15/CP00/EA",
        unit="I15",
        frequency="M",
        as_of="2026-11-17T20:00:00Z",
        observations=[{"period": "2026-09-01", "value": "zz"}],
    )
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.inflation.contribution_to_hicp",
        item_type="methode",
        nature="connaissance_reutilisable",
        title_fr="Contribution à l'IPCH",
        title_en="Contribution to the HICP",
        statement="La contribution publiée est recalculée par l'AQE.",
        limits="Pas de soustraction improvisée.",
    )
    knowledge.attach_evidence(
        item["canonical_key"],
        actor="investigation",
        evidence_kind="jeu_de_donnees",
        target_id=snapshot["snapshot_id"],
        target_version=snapshot["content_hash"],
        role="calcul",
    )
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    stored = source.snapshots[snapshot["snapshot_id"]]
    before = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert "source courante" not in render_review_html(knowledge, actor="validation")
    stored["source_id"] = ""
    cleared = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert cleared != before
    cleared_html = render_review_html(knowledge, actor="validation")
    assert " — source-jeu eurostat" in cleared_html
    assert "source courante" not in cleared_html
    stored["source_id"] = "eurostat"
    assert packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation")) == before
    stored["source_id"] = "crossref"
    after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert after != before
    html = render_review_html(knowledge, actor="validation")
    assert " — source courante crossref" in html
    assert "zz" not in html
    assert after in html
    cited = render_citations(knowledge, [item["canonical_key"]], actor="response")
    assert " — source courante crossref" in cited["html"]
    assert "zz" not in cited["html"]
    stored["source_id"] = "src2"
    spanned = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert spanned != after
    assert " — source courante src2" in render_review_html(knowledge, actor="validation")
    stored["source_id"] = "eurostat"
    assert packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation")) == before
    stored["source_id"] = "crossref"
    try:
        decide_matching_packet(
            knowledge,
            item["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans la source courante de la série acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"


def test_the_current_series_hash_enters_the_digest_when_it_differs():
    governance = Governance(Clock(datetime(2026, 11, 17, 21, 0, tzinfo=timezone.utc)))
    register_institutional_sources(governance)
    source = SourceData(governance)
    knowledge = CoreKnowledge(governance, source_data=source)
    snapshot = source.ingest(
        actor="source_data",
        source_id="eurostat",
        series_ref="prc_hicp_minr/M/I15/CP00/EA",
        unit="I15",
        frequency="M",
        as_of="2026-11-17T20:00:00Z",
        observations=[{"period": "2026-09-01", "value": "zz"}],
    )
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.inflation.contribution_to_hicp",
        item_type="methode",
        nature="connaissance_reutilisable",
        title_fr="Contribution à l'IPCH",
        title_en="Contribution to the HICP",
        statement="La contribution publiée est recalculée par l'AQE.",
        limits="Pas de soustraction improvisée.",
    )
    knowledge.attach_evidence(
        item["canonical_key"],
        actor="investigation",
        evidence_kind="jeu_de_donnees",
        target_id=snapshot["snapshot_id"],
        target_version=snapshot["content_hash"],
        role="calcul",
    )
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    stored = source.snapshots[snapshot["snapshot_id"]]
    original = snapshot["content_hash"]
    before = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert "empreinte courante de la série" not in render_review_html(knowledge, actor="validation")
    stored["content_hash"] = ""
    assert packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation")) == before
    stored["content_hash"] = "aa" * 32
    after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert after != before
    html = render_review_html(knowledge, actor="validation")
    assert f" — empreinte courante de la série {'aa' * 32}" in html
    assert "zz" not in html
    assert after in html
    cited = render_citations(knowledge, [item["canonical_key"]], actor="response")
    assert f" — empreinte courante de la série {'aa' * 32}" in cited["html"]
    assert "zz" not in cited["html"]
    stored["content_hash"] = "bb" * 32
    spanned = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert spanned != after
    assert f" — empreinte courante de la série {'bb' * 32}" in render_review_html(knowledge, actor="validation")
    stored["content_hash"] = original
    assert packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation")) == before
    stored["content_hash"] = "aa" * 32
    try:
        decide_matching_packet(
            knowledge,
            item["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans l'empreinte courante de la série acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"


def test_a_changed_series_body_enters_the_digest_without_the_observations():
    governance = Governance(Clock(datetime(2026, 11, 17, 21, 0, tzinfo=timezone.utc)))
    register_institutional_sources(governance)
    source = SourceData(governance)
    knowledge = CoreKnowledge(governance, source_data=source)
    snapshot = source.ingest(
        actor="source_data",
        source_id="eurostat",
        series_ref="prc_hicp_minr/M/I15/CP00/EA",
        unit="I15",
        frequency="M",
        as_of="2026-11-17T20:00:00Z",
        observations=[{"period": "2026-09-01", "value": "zz"}],
    )
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.inflation.contribution_to_hicp",
        item_type="methode",
        nature="connaissance_reutilisable",
        title_fr="Contribution à l'IPCH",
        title_en="Contribution to the HICP",
        statement="La contribution publiée est recalculée par l'AQE.",
        limits="Pas de soustraction improvisée.",
    )
    knowledge.attach_evidence(
        item["canonical_key"],
        actor="investigation",
        evidence_kind="jeu_de_donnees",
        target_id=snapshot["snapshot_id"],
        target_version=snapshot["content_hash"],
        role="calcul",
    )
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    stored = source.snapshots[snapshot["snapshot_id"]]
    original = [dict(row) for row in stored["observations"]]
    before = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert "empreinte du contenu" not in render_review_html(knowledge, actor="validation")
    stored["observations"] = [{"period": "2026-09-01", "value": "yy"}]
    after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert after != before
    changed = fingerprint(
        {
            "dataset_id": stored["dataset_id"],
            "as_of": stored["as_of"],
            "observations": stored["observations"],
            "quality": stored["quality"],
        }
    )
    html = render_review_html(knowledge, actor="validation")
    assert f" — empreinte du contenu {changed}" in html
    assert "empreinte courante de la série" not in html
    assert "yy" not in html
    assert "zz" not in html
    assert after in html
    cited = render_citations(knowledge, [item["canonical_key"]], actor="response")
    assert f" — empreinte du contenu {changed}" in cited["html"]
    assert "yy" not in cited["html"]
    stored["observations"] = [{"period": "2026-09-01", "value": "ww"}]
    spanned = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert spanned != after
    html = render_review_html(knowledge, actor="validation")
    assert "ww" not in html
    assert "yy" not in html
    stored["observations"] = original
    assert packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation")) == before
    stored["observations"] = [{"period": "2026-09-01", "value": "yy"}]
    try:
        decide_matching_packet(
            knowledge,
            item["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans le contenu recalculé de la série acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"


def test_a_dataset_unit_enters_the_digest_when_it_differs_from_the_series():
    governance = Governance(Clock(datetime(2026, 11, 17, 21, 0, tzinfo=timezone.utc)))
    register_institutional_sources(governance)
    source = SourceData(governance)
    knowledge = CoreKnowledge(governance, source_data=source)
    snapshot = source.ingest(
        actor="source_data",
        source_id="eurostat",
        series_ref="prc_hicp_minr/M/I15/CP00/EA",
        unit="I15",
        frequency="M",
        as_of="2026-11-17T20:00:00Z",
        observations=[{"period": "2026-09-01", "value": "zz"}],
    )
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.inflation.contribution_to_hicp",
        item_type="methode",
        nature="connaissance_reutilisable",
        title_fr="Contribution à l'IPCH",
        title_en="Contribution to the HICP",
        statement="La contribution publiée est recalculée par l'AQE.",
        limits="Pas de soustraction improvisée.",
    )
    knowledge.attach_evidence(
        item["canonical_key"],
        actor="investigation",
        evidence_kind="jeu_de_donnees",
        target_id=snapshot["snapshot_id"],
        target_version=snapshot["content_hash"],
        role="calcul",
    )
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    dataset = source.datasets[snapshot["dataset_id"]]
    before = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert "unité-jeu" not in render_review_html(knowledge, actor="validation")
    dataset["unit"] = ""
    assert packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation")) == before
    dataset["unit"] = "IW"
    after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert after != before
    html = render_review_html(knowledge, actor="validation")
    assert " — unité-jeu IW" in html
    assert " — unité I15" in html
    assert "zz" not in html
    assert after in html
    cited = render_citations(knowledge, [item["canonical_key"]], actor="response")
    assert " — unité-jeu IW" in cited["html"]
    assert "zz" not in cited["html"]
    dataset["unit"] = "PC_PNT"
    spanned = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert spanned != after
    assert " — unité-jeu PC_PNT" in render_review_html(knowledge, actor="validation")
    dataset["unit"] = "I15"
    assert packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation")) == before
    dataset["unit"] = "IW"
    try:
        decide_matching_packet(
            knowledge,
            item["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans l'unité du jeu acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"


def test_a_dataset_frequency_enters_the_digest_when_it_differs_from_the_series():
    governance = Governance(Clock(datetime(2026, 11, 17, 21, 0, tzinfo=timezone.utc)))
    register_institutional_sources(governance)
    source = SourceData(governance)
    knowledge = CoreKnowledge(governance, source_data=source)
    snapshot = source.ingest(
        actor="source_data",
        source_id="eurostat",
        series_ref="prc_hicp_minr/M/I15/CP00/EA",
        unit="I15",
        frequency="M",
        as_of="2026-11-17T20:00:00Z",
        observations=[{"period": "2026-09-01", "value": "zz"}],
    )
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.inflation.contribution_to_hicp",
        item_type="methode",
        nature="connaissance_reutilisable",
        title_fr="Contribution à l'IPCH",
        title_en="Contribution to the HICP",
        statement="La contribution publiée est recalculée par l'AQE.",
        limits="Pas de soustraction improvisée.",
    )
    knowledge.attach_evidence(
        item["canonical_key"],
        actor="investigation",
        evidence_kind="jeu_de_donnees",
        target_id=snapshot["snapshot_id"],
        target_version=snapshot["content_hash"],
        role="calcul",
    )
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    dataset = source.datasets[snapshot["dataset_id"]]
    before = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert "fréquence-jeu" not in render_review_html(knowledge, actor="validation")
    dataset["frequency"] = ""
    assert packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation")) == before
    dataset["frequency"] = "A"
    after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert after != before
    html = render_review_html(knowledge, actor="validation")
    assert " — fréquence-jeu A" in html
    assert " — fréquence M" in html
    assert "zz" not in html
    assert after in html
    cited = render_citations(knowledge, [item["canonical_key"]], actor="response")
    assert " — fréquence-jeu A" in cited["html"]
    assert "zz" not in cited["html"]
    dataset["frequency"] = "A2"
    try:
        render_review_html(knowledge, actor="validation")
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "chiffre" in error.cause
    else:
        raise AssertionError("fréquence du jeu chiffrée affichée")
    dataset["frequency"] = "Q"
    spanned = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert spanned != after
    assert " — fréquence-jeu Q" in render_review_html(knowledge, actor="validation")
    dataset["frequency"] = "M"
    assert packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation")) == before
    dataset["frequency"] = "A"
    try:
        decide_matching_packet(
            knowledge,
            item["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans la fréquence du jeu acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"


def test_a_dataset_currency_enters_the_digest_when_it_differs_from_the_series():
    governance = Governance(Clock(datetime(2026, 11, 17, 21, 0, tzinfo=timezone.utc)))
    register_institutional_sources(governance)
    source = SourceData(governance)
    knowledge = CoreKnowledge(governance, source_data=source)
    snapshot = source.ingest(
        actor="source_data",
        source_id="eurostat",
        series_ref="prc_hicp_minr/M/I15/CP00/EA",
        unit="I15",
        frequency="M",
        as_of="2026-11-17T20:00:00Z",
        observations=[{"period": "2026-09-01", "value": "zz"}],
    )
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.inflation.contribution_to_hicp",
        item_type="methode",
        nature="connaissance_reutilisable",
        title_fr="Contribution à l'IPCH",
        title_en="Contribution to the HICP",
        statement="La contribution publiée est recalculée par l'AQE.",
        limits="Pas de soustraction improvisée.",
    )
    knowledge.attach_evidence(
        item["canonical_key"],
        actor="investigation",
        evidence_kind="jeu_de_donnees",
        target_id=snapshot["snapshot_id"],
        target_version=snapshot["content_hash"],
        role="calcul",
    )
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    dataset = source.datasets[snapshot["dataset_id"]]
    before = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert "devise-jeu" not in render_review_html(knowledge, actor="validation")
    dataset["currency"] = ""
    assert packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation")) == before
    dataset["currency"] = "EUR"
    after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert after != before
    html = render_review_html(knowledge, actor="validation")
    assert " — devise-jeu EUR" in html
    assert " — devise EUR" not in html
    assert "zz" not in html
    assert after in html
    cited = render_citations(knowledge, [item["canonical_key"]], actor="response")
    assert " — devise-jeu EUR" in cited["html"]
    assert "zz" not in cited["html"]
    dataset["currency"] = "E2"
    try:
        render_review_html(knowledge, actor="validation")
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "chiffre" in error.cause
    else:
        raise AssertionError("devise du jeu chiffrée affichée")
    dataset["currency"] = "USD"
    spanned = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert spanned != after
    assert " — devise-jeu USD" in render_review_html(knowledge, actor="validation")
    dataset["currency"] = ""
    assert packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation")) == before
    dataset["currency"] = "EUR"
    try:
        decide_matching_packet(
            knowledge,
            item["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans la devise du jeu acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"


def test_a_dataset_series_ref_enters_the_digest_when_it_differs_from_the_series():
    governance = Governance(Clock(datetime(2026, 11, 17, 21, 0, tzinfo=timezone.utc)))
    register_institutional_sources(governance)
    source = SourceData(governance)
    knowledge = CoreKnowledge(governance, source_data=source)
    snapshot = source.ingest(
        actor="source_data",
        source_id="eurostat",
        series_ref="prc_hicp_minr/M/I15/CP00/EA",
        unit="I15",
        frequency="M",
        as_of="2026-11-17T20:00:00Z",
        observations=[{"period": "2026-09-01", "value": "zz"}],
    )
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.inflation.contribution_to_hicp",
        item_type="methode",
        nature="connaissance_reutilisable",
        title_fr="Contribution à l'IPCH",
        title_en="Contribution to the HICP",
        statement="La contribution publiée est recalculée par l'AQE.",
        limits="Pas de soustraction improvisée.",
    )
    knowledge.attach_evidence(
        item["canonical_key"],
        actor="investigation",
        evidence_kind="jeu_de_donnees",
        target_id=snapshot["snapshot_id"],
        target_version=snapshot["content_hash"],
        role="calcul",
    )
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    dataset = source.datasets[snapshot["dataset_id"]]
    before = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert "référence-jeu" not in render_review_html(knowledge, actor="validation")
    dataset["series_ref"] = ""
    assert packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation")) == before
    dataset["series_ref"] = "prc_hicp_iw/A/IW/CP00/EA"
    after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert after != before
    html = render_review_html(knowledge, actor="validation")
    assert " — référence-jeu prc_hicp_iw/A/IW/CP00/EA" in html
    assert " — référence prc_hicp_minr/M/I15/CP00/EA" in html
    assert "zz" not in html
    assert after in html
    cited = render_citations(knowledge, [item["canonical_key"]], actor="response")
    assert " — référence-jeu prc_hicp_iw/A/IW/CP00/EA" in cited["html"]
    assert "zz" not in cited["html"]
    dataset["series_ref"] = "prc_hicp_ctr/M/PC_PNT/CP00/EA"
    spanned = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert spanned != after
    assert " — référence-jeu prc_hicp_ctr/M/PC_PNT/CP00/EA" in render_review_html(
        knowledge, actor="validation"
    )
    dataset["series_ref"] = "prc_hicp_minr/M/I15/CP00/EA"
    assert packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation")) == before
    dataset["series_ref"] = "prc_hicp_iw/A/IW/CP00/EA"
    try:
        decide_matching_packet(
            knowledge,
            item["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans la référence du jeu acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"


def test_a_dataset_source_enters_the_digest_when_it_differs_from_the_series():
    governance = Governance(Clock(datetime(2026, 11, 17, 21, 0, tzinfo=timezone.utc)))
    register_institutional_sources(governance)
    source = SourceData(governance)
    knowledge = CoreKnowledge(governance, source_data=source)
    snapshot = source.ingest(
        actor="source_data",
        source_id="eurostat",
        series_ref="prc_hicp_minr/M/I15/CP00/EA",
        unit="I15",
        frequency="M",
        as_of="2026-11-17T20:00:00Z",
        observations=[{"period": "2026-09-01", "value": "zz"}],
    )
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.inflation.contribution_to_hicp",
        item_type="methode",
        nature="connaissance_reutilisable",
        title_fr="Contribution à l'IPCH",
        title_en="Contribution to the HICP",
        statement="La contribution publiée est recalculée par l'AQE.",
        limits="Pas de soustraction improvisée.",
    )
    knowledge.attach_evidence(
        item["canonical_key"],
        actor="investigation",
        evidence_kind="jeu_de_donnees",
        target_id=snapshot["snapshot_id"],
        target_version=snapshot["content_hash"],
        role="calcul",
    )
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    dataset = source.datasets[snapshot["dataset_id"]]
    before = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    html = render_review_html(knowledge, actor="validation")
    assert "source-jeu" not in html
    assert "source courante" not in html
    dataset["source_id"] = ""
    assert packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation")) == before
    dataset["source_id"] = "ecb"
    after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert after != before
    html = render_review_html(knowledge, actor="validation")
    assert " — source-jeu ecb" in html
    assert " — eurostat" in html
    assert "source courante" not in html
    assert "zz" not in html
    assert after in html
    cited = render_citations(knowledge, [item["canonical_key"]], actor="response")
    assert " — source-jeu ecb" in cited["html"]
    assert "zz" not in cited["html"]
    dataset["source_id"] = "src2"
    spanned = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert spanned != after
    assert " — source-jeu src2" in render_review_html(knowledge, actor="validation")
    dataset["source_id"] = "eurostat"
    assert packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation")) == before
    dataset["source_id"] = "ecb"
    try:
        decide_matching_packet(
            knowledge,
            item["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans la source du jeu acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"


def test_a_series_unit_is_part_of_the_packet_digest():
    governance = Governance(Clock(datetime(2026, 11, 17, 21, 0, tzinfo=timezone.utc)))
    register_institutional_sources(governance)
    source = SourceData(governance)
    knowledge = CoreKnowledge(governance, source_data=source)
    snapshot = source.ingest(
        actor="source_data",
        source_id="eurostat",
        series_ref="prc_hicp_minr/M/I15/CP00/EA",
        unit="I15",
        frequency="M",
        as_of="2026-11-17T20:00:00Z",
        observations=[{"period": "2026-09-01", "value": "zz"}],
    )
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.inflation.contribution_to_hicp",
        item_type="methode",
        nature="connaissance_reutilisable",
        title_fr="Contribution à l'IPCH",
        title_en="Contribution to the HICP",
        statement="La contribution publiée est recalculée par l'AQE.",
        limits="Pas de soustraction improvisée.",
    )
    knowledge.attach_evidence(
        item["canonical_key"],
        actor="investigation",
        evidence_kind="jeu_de_donnees",
        target_id=snapshot["snapshot_id"],
        target_version=snapshot["content_hash"],
        role="calcul",
    )
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    stored = source.snapshots[snapshot["snapshot_id"]]
    stored["unit"] = ""
    before = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    html = render_review_html(knowledge, actor="validation")
    assert " — unité " not in html
    assert "zz" not in html
    stored["unit"] = "I15"
    after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert after != before
    assert " — unité I15" in render_review_html(knowledge, actor="validation")
    stored["unit"] = "IW"
    spanned = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert spanned != after
    html = render_review_html(knowledge, actor="validation")
    assert " — unité IW" in html
    assert "zz" not in html
    assert spanned in html
    cited = render_citations(knowledge, [item["canonical_key"]], actor="response")
    assert " — unité IW" in cited["html"]
    assert "zz" not in cited["html"]
    try:
        decide_matching_packet(
            knowledge,
            item["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans l'unité de la série acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"


def test_a_series_frequency_is_part_of_the_packet_digest():
    governance = Governance(Clock(datetime(2026, 11, 17, 21, 0, tzinfo=timezone.utc)))
    register_institutional_sources(governance)
    source = SourceData(governance)
    knowledge = CoreKnowledge(governance, source_data=source)
    snapshot = source.ingest(
        actor="source_data",
        source_id="eurostat",
        series_ref="prc_hicp_minr/M/I15/CP00/EA",
        unit="I15",
        frequency="M",
        as_of="2026-11-17T20:00:00Z",
        observations=[{"period": "2026-09-01", "value": "zz"}],
    )
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.inflation.contribution_to_hicp",
        item_type="methode",
        nature="connaissance_reutilisable",
        title_fr="Contribution à l'IPCH",
        title_en="Contribution to the HICP",
        statement="La contribution publiée est recalculée par l'AQE.",
        limits="Pas de soustraction improvisée.",
    )
    knowledge.attach_evidence(
        item["canonical_key"],
        actor="investigation",
        evidence_kind="jeu_de_donnees",
        target_id=snapshot["snapshot_id"],
        target_version=snapshot["content_hash"],
        role="calcul",
    )
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    stored = source.snapshots[snapshot["snapshot_id"]]
    stored["frequency"] = ""
    before = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    html = render_review_html(knowledge, actor="validation")
    assert " — fréquence " not in html
    assert "zz" not in html
    stored["frequency"] = "M"
    after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert after != before
    assert " — fréquence M" in render_review_html(knowledge, actor="validation")
    stored["frequency"] = "M1"
    try:
        render_review_html(knowledge, actor="validation")
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "chiffre" in error.cause
    else:
        raise AssertionError("fréquence chiffrée affichée")
    stored["frequency"] = "A"
    spanned = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert spanned != after
    html = render_review_html(knowledge, actor="validation")
    assert " — fréquence A" in html
    assert "zz" not in html
    assert spanned in html
    cited = render_citations(knowledge, [item["canonical_key"]], actor="response")
    assert " — fréquence A" in cited["html"]
    assert "zz" not in cited["html"]
    try:
        decide_matching_packet(
            knowledge,
            item["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans la fréquence de la série acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"


def test_a_series_reference_is_part_of_the_packet_digest():
    governance = Governance(Clock(datetime(2026, 11, 17, 21, 0, tzinfo=timezone.utc)))
    register_institutional_sources(governance)
    source = SourceData(governance)
    knowledge = CoreKnowledge(governance, source_data=source)
    snapshot = source.ingest(
        actor="source_data",
        source_id="eurostat",
        series_ref="prc_hicp_minr/M/I15/CP00/EA",
        unit="I15",
        frequency="M",
        as_of="2026-11-17T20:00:00Z",
        observations=[{"period": "2026-09-01", "value": "zz"}],
    )
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.inflation.contribution_to_hicp",
        item_type="methode",
        nature="connaissance_reutilisable",
        title_fr="Contribution à l'IPCH",
        title_en="Contribution to the HICP",
        statement="La contribution publiée est recalculée par l'AQE.",
        limits="Pas de soustraction improvisée.",
    )
    knowledge.attach_evidence(
        item["canonical_key"],
        actor="investigation",
        evidence_kind="jeu_de_donnees",
        target_id=snapshot["snapshot_id"],
        target_version=snapshot["content_hash"],
        role="calcul",
    )
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    stored = source.snapshots[snapshot["snapshot_id"]]
    stored["series_ref"] = ""
    before = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    html = render_review_html(knowledge, actor="validation")
    assert " — référence " not in html
    assert "zz" not in html
    stored["series_ref"] = "prc_hicp_minr/M/I15/CP00/EA"
    after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert after != before
    assert " — référence prc_hicp_minr/M/I15/CP00/EA" in render_review_html(knowledge, actor="validation")
    stored["series_ref"] = "prc_hicp_iw/A/IW/CP00/EA"
    spanned = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert spanned != after
    html = render_review_html(knowledge, actor="validation")
    assert " — référence prc_hicp_iw/A/IW/CP00/EA" in html
    assert "zz" not in html
    assert "%" not in html
    assert spanned in html
    cited = render_citations(knowledge, [item["canonical_key"]], actor="response")
    assert " — référence prc_hicp_iw/A/IW/CP00/EA" in cited["html"]
    assert "zz" not in cited["html"]
    try:
        decide_matching_packet(
            knowledge,
            item["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans la référence de la série acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"


def test_a_series_currency_is_part_of_the_packet_digest():
    governance = Governance(Clock(datetime(2026, 11, 17, 21, 0, tzinfo=timezone.utc)))
    register_institutional_sources(governance)
    source = SourceData(governance)
    knowledge = CoreKnowledge(governance, source_data=source)
    snapshot = source.ingest(
        actor="source_data",
        source_id="eurostat",
        series_ref="prc_hicp_minr/M/I15/CP00/EA",
        unit="I15",
        frequency="M",
        as_of="2026-11-17T20:00:00Z",
        observations=[{"period": "2026-09-01", "value": "zz"}],
    )
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.inflation.contribution_to_hicp",
        item_type="methode",
        nature="connaissance_reutilisable",
        title_fr="Contribution à l'IPCH",
        title_en="Contribution to the HICP",
        statement="La contribution publiée est recalculée par l'AQE.",
        limits="Pas de soustraction improvisée.",
    )
    knowledge.attach_evidence(
        item["canonical_key"],
        actor="investigation",
        evidence_kind="jeu_de_donnees",
        target_id=snapshot["snapshot_id"],
        target_version=snapshot["content_hash"],
        role="calcul",
    )
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    before = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    html = render_review_html(knowledge, actor="validation")
    assert " — devise " not in html
    assert "zz" not in html
    stored = source.snapshots[snapshot["snapshot_id"]]
    stored["currency"] = "EUR"
    after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert after != before
    assert " — devise EUR" in render_review_html(knowledge, actor="validation")
    stored["currency"] = "EUR1"
    try:
        render_review_html(knowledge, actor="validation")
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "chiffre" in error.cause
    else:
        raise AssertionError("devise chiffrée affichée")
    stored["currency"] = "USD"
    spanned = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert spanned != after
    html = render_review_html(knowledge, actor="validation")
    assert " — devise USD" in html
    assert "zz" not in html
    assert spanned in html
    cited = render_citations(knowledge, [item["canonical_key"]], actor="response")
    assert " — devise USD" in cited["html"]
    assert "zz" not in cited["html"]
    try:
        decide_matching_packet(
            knowledge,
            item["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans la devise de la série acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"


def test_a_series_retrieval_time_is_part_of_the_packet_digest():
    governance = Governance(Clock(datetime(2026, 11, 17, 21, 0, tzinfo=timezone.utc)))
    register_institutional_sources(governance)
    source = SourceData(governance)
    knowledge = CoreKnowledge(governance, source_data=source)
    snapshot = source.ingest(
        actor="source_data",
        source_id="eurostat",
        series_ref="prc_hicp_minr/M/I15/CP00/EA",
        unit="I15",
        frequency="M",
        as_of="2026-11-17T20:00:00Z",
        observations=[{"period": "2026-09-01", "value": "zz"}],
    )
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.inflation.contribution_to_hicp",
        item_type="methode",
        nature="connaissance_reutilisable",
        title_fr="Contribution à l'IPCH",
        title_en="Contribution to the HICP",
        statement="La contribution publiée est recalculée par l'AQE.",
        limits="Pas de soustraction improvisée.",
    )
    knowledge.attach_evidence(
        item["canonical_key"],
        actor="investigation",
        evidence_kind="jeu_de_donnees",
        target_id=snapshot["snapshot_id"],
        target_version=snapshot["content_hash"],
        role="calcul",
    )
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    stored = source.snapshots[snapshot["snapshot_id"]]
    stored["retrieved_at"] = ""
    before = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    html = render_review_html(knowledge, actor="validation")
    assert " — relevé le " not in html
    assert "zz" not in html
    stored["retrieved_at"] = "2026-11-17T20:00:00Z"
    after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert after != before
    assert " — relevé le 2026-11-17T21:00:00+0100" in render_review_html(knowledge, actor="validation")
    stored["retrieved_at"] = "2026-11-17T21:00:00Z"
    spanned = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
    assert spanned != after
    html = render_review_html(knowledge, actor="validation")
    assert " — relevé le 2026-11-17T22:00:00+0100" in html
    assert "zz" not in html
    assert spanned in html
    cited = render_citations(knowledge, [item["canonical_key"]], actor="response")
    assert " — relevé le 2026-11-17T22:00:00+0100" in cited["html"]
    assert "zz" not in cited["html"]
    try:
        decide_matching_packet(
            knowledge,
            item["canonical_key"],
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=before,
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "périmé" in error.cause
    else:
        raise AssertionError("empreinte sans l'heure de relevé de la série acceptée")
    assert knowledge.items[item["canonical_key"]]["status"] == "under_review"


def test_a_method_implementation_status_is_part_of_the_packet_digest():
    registry = default_registry()
    method_id = "aqe.placeholder.identity"
    previous = registry.get(method_id).implementation_status
    knowledge, _document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.elasticity_method",
        item_type="methode",
        nature="connaissance_reutilisable",
        title_fr="Méthode d'élasticité",
        title_en="Elasticity method",
        statement="Estimer l'élasticité-prix à partir de la définition.",
        limits="Ne calcule aucun chiffre ici.",
    )
    knowledge.attach_evidence(
        item["canonical_key"],
        actor="investigation",
        evidence_kind="methode_aqe",
        target_id=method_id,
        target_version="0.1",
        role="calcul",
    )
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    try:
        registry.mark_implementation(method_id, "verifie")
        verified = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
        assert " — implémentation verifie" in render_review_html(knowledge, actor="validation")
        registry.mark_implementation(method_id, "implemente")
        implemented = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
        assert implemented != verified
        html = render_review_html(knowledge, actor="validation")
        assert " — implémentation implemente" in html
        assert implemented in html
        cited = render_citations(knowledge, [item["canonical_key"]], actor="response")
        assert " — implémentation implemente" in cited["html"]
        try:
            _implementation_line({"implementation_status": "v2"}, "un chiffre est entré dans l'écran de revue")
        except AssetError as error:
            assert error.code == PRECONDITION_FAILED
            assert "chiffre" in error.cause
        else:
            raise AssertionError("statut d'implémentation chiffré affiché")
        try:
            decide_matching_packet(
                knowledge,
                item["canonical_key"],
                actor="validation",
                decision="complements",
                checklist={key: False for key in CHECKLIST_KEYS},
                packet_hash=verified,
            )
        except AssetError as error:
            assert error.code == PRECONDITION_FAILED
            assert "périmé" in error.cause
        else:
            raise AssertionError("empreinte sans le statut d'implémentation acceptée")
        assert knowledge.items[item["canonical_key"]]["status"] == "under_review"
    finally:
        registry.mark_implementation(method_id, previous)


def test_a_method_question_is_part_of_the_packet_digest():
    registry = default_registry()
    method_id = "aqe.placeholder.identity"
    original = registry.get(method_id)
    knowledge, _document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.elasticity_method",
        item_type="methode",
        nature="connaissance_reutilisable",
        title_fr="Méthode d'élasticité",
        title_en="Elasticity method",
        statement="Estimer l'élasticité-prix à partir de la définition.",
        limits="Ne calcule aucun chiffre ici.",
    )
    knowledge.attach_evidence(
        item["canonical_key"],
        actor="investigation",
        evidence_kind="methode_aqe",
        target_id=method_id,
        target_version="0.1",
        role="calcul",
    )
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    try:
        registry.put(replace(original, question=""))
        before = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
        assert " — question " not in render_review_html(knowledge, actor="validation")
        registry.put(replace(original, question="Décrire la grandeur fournie."))
        after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
        assert after != before
        assert " — question « Décrire la grandeur fournie. »" in render_review_html(
            knowledge, actor="validation"
        )
        try:
            _question_line({"question": "Décrire la grandeur 2."}, "un chiffre est entré dans l'écran de revue")
        except AssetError as error:
            assert error.code == PRECONDITION_FAILED
            assert "chiffre" in error.cause
        else:
            raise AssertionError("question chiffrée affichée")
        registry.put(replace(original, question="Nommer la grandeur fournie."))
        spanned = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
        assert spanned != after
        html = render_review_html(knowledge, actor="validation")
        assert " — question « Nommer la grandeur fournie. »" in html
        assert spanned in html
        cited = render_citations(knowledge, [item["canonical_key"]], actor="response")
        assert " — question « Nommer la grandeur fournie. »" in cited["html"]
        try:
            decide_matching_packet(
                knowledge,
                item["canonical_key"],
                actor="validation",
                decision="complements",
                checklist={key: False for key in CHECKLIST_KEYS},
                packet_hash=before,
            )
        except AssetError as error:
            assert error.code == PRECONDITION_FAILED
            assert "périmé" in error.cause
        else:
            raise AssertionError("empreinte sans la question de la méthode acceptée")
        assert knowledge.items[item["canonical_key"]]["status"] == "under_review"
    finally:
        registry.put(original)


def test_a_method_exclusion_is_part_of_the_packet_digest():
    registry = default_registry()
    method_id = "aqe.placeholder.identity"
    original = registry.get(method_id)
    knowledge, _document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.elasticity_method",
        item_type="methode",
        nature="connaissance_reutilisable",
        title_fr="Méthode d'élasticité",
        title_en="Elasticity method",
        statement="Estimer l'élasticité-prix à partir de la définition.",
        limits="Ne calcule aucun chiffre ici.",
    )
    knowledge.attach_evidence(
        item["canonical_key"],
        actor="investigation",
        evidence_kind="methode_aqe",
        target_id=method_id,
        target_version="0.1",
        role="calcul",
    )
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    try:
        registry.put(replace(original, when_not_to_use=""))
        before = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
        assert " — hors usage " not in render_review_html(knowledge, actor="validation")
        registry.put(replace(original, when_not_to_use="Tout calcul économique."))
        after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
        assert after != before
        assert " — hors usage « Tout calcul économique. »" in render_review_html(
            knowledge, actor="validation"
        )
        try:
            _exclusion_line(
                {"when_not_to_use": "Tout calcul 2."},
                "un chiffre est entré dans l'écran de revue",
            )
        except AssetError as error:
            assert error.code == PRECONDITION_FAILED
            assert "chiffre" in error.cause
        else:
            raise AssertionError("hors-usage chiffré affiché")
        registry.put(replace(original, when_not_to_use="Tout calcul financier."))
        spanned = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
        assert spanned != after
        html = render_review_html(knowledge, actor="validation")
        assert " — hors usage « Tout calcul financier. »" in html
        assert spanned in html
        cited = render_citations(knowledge, [item["canonical_key"]], actor="response")
        assert " — hors usage « Tout calcul financier. »" in cited["html"]
        try:
            decide_matching_packet(
                knowledge,
                item["canonical_key"],
                actor="validation",
                decision="complements",
                checklist={key: False for key in CHECKLIST_KEYS},
                packet_hash=before,
            )
        except AssetError as error:
            assert error.code == PRECONDITION_FAILED
            assert "périmé" in error.cause
        else:
            raise AssertionError("empreinte sans le hors-usage de la méthode acceptée")
        assert knowledge.items[item["canonical_key"]]["status"] == "under_review"
    finally:
        registry.put(original)


def test_a_method_family_is_part_of_the_packet_digest():
    registry = default_registry()
    method_id = "aqe.placeholder.identity"
    original = registry.get(method_id)
    knowledge, _document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.elasticity_method",
        item_type="methode",
        nature="connaissance_reutilisable",
        title_fr="Méthode d'élasticité",
        title_en="Elasticity method",
        statement="Estimer l'élasticité-prix à partir de la définition.",
        limits="Ne calcule aucun chiffre ici.",
    )
    knowledge.attach_evidence(
        item["canonical_key"],
        actor="investigation",
        evidence_kind="methode_aqe",
        target_id=method_id,
        target_version="0.1",
        role="calcul",
    )
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    try:
        assert _method_family({"evidence_kind": "document", "target_id": method_id}) == ""
        before = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
        assert " — famille f00" in render_review_html(knowledge, actor="validation")
        registry.put(replace(original, family="f14"))
        after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
        assert after != before
        assert " — famille f14" in render_review_html(knowledge, actor="validation")
        registry.put(replace(original, family="f99"))
        spanned = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
        assert spanned != after
        html = render_review_html(knowledge, actor="validation")
        assert " — famille f99" in html
        assert spanned in html
        cited = render_citations(knowledge, [item["canonical_key"]], actor="response")
        assert " — famille f99" in cited["html"]
        try:
            decide_matching_packet(
                knowledge,
                item["canonical_key"],
                actor="validation",
                decision="complements",
                checklist={key: False for key in CHECKLIST_KEYS},
                packet_hash=before,
            )
        except AssetError as error:
            assert error.code == PRECONDITION_FAILED
            assert "périmé" in error.cause
        else:
            raise AssertionError("empreinte sans la famille de la méthode acceptée")
        assert knowledge.items[item["canonical_key"]]["status"] == "under_review"
    finally:
        registry.put(original)


def test_a_method_catalog_level_is_part_of_the_packet_digest():
    registry = default_registry()
    method_id = "aqe.placeholder.identity"
    original = registry.get(method_id)
    knowledge, _document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.elasticity_method",
        item_type="methode",
        nature="connaissance_reutilisable",
        title_fr="Méthode d'élasticité",
        title_en="Elasticity method",
        statement="Estimer l'élasticité-prix à partir de la définition.",
        limits="Ne calcule aucun chiffre ici.",
    )
    knowledge.attach_evidence(
        item["canonical_key"],
        actor="investigation",
        evidence_kind="methode_aqe",
        target_id=method_id,
        target_version="0.1",
        role="calcul",
    )
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    try:
        assert _method_level({"evidence_kind": "document", "target_id": method_id}) == ""
        before = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
        assert " — niveau de méthode N1" in render_review_html(knowledge, actor="validation")
        registry.put(replace(original, level="N2"))
        after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
        assert after != before
        assert " — niveau de méthode N2" in render_review_html(knowledge, actor="validation")
        registry.put(replace(original, level="N3"))
        spanned = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
        assert spanned != after
        html = render_review_html(knowledge, actor="validation")
        assert " — niveau de méthode N3" in html
        assert spanned in html
        cited = render_citations(knowledge, [item["canonical_key"]], actor="response")
        assert " — niveau de méthode N3" in cited["html"]
        try:
            decide_matching_packet(
                knowledge,
                item["canonical_key"],
                actor="validation",
                decision="complements",
                checklist={key: False for key in CHECKLIST_KEYS},
                packet_hash=before,
            )
        except AssetError as error:
            assert error.code == PRECONDITION_FAILED
            assert "périmé" in error.cause
        else:
            raise AssertionError("empreinte sans le niveau de catalogue acceptée")
        assert knowledge.items[item["canonical_key"]]["status"] == "under_review"
    finally:
        registry.put(original)


def test_a_method_usage_is_part_of_the_packet_digest():
    registry = default_registry()
    method_id = "aqe.placeholder.identity"
    original = registry.get(method_id)
    knowledge, _document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.elasticity_method",
        item_type="methode",
        nature="connaissance_reutilisable",
        title_fr="Méthode d'élasticité",
        title_en="Elasticity method",
        statement="Estimer l'élasticité-prix à partir de la définition.",
        limits="Ne calcule aucun chiffre ici.",
    )
    knowledge.attach_evidence(
        item["canonical_key"],
        actor="investigation",
        evidence_kind="methode_aqe",
        target_id=method_id,
        target_version="0.1",
        role="calcul",
    )
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    try:
        assert _method_usage({"evidence_kind": "document", "target_id": method_id}) == ""
        registry.put(replace(original, when_to_use=""))
        before = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
        assert " — usage " not in render_review_html(knowledge, actor="validation")
        registry.put(replace(original, when_to_use="Vérifier le squelette du moteur."))
        after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
        assert after != before
        assert " — usage « Vérifier le squelette du moteur. »" in render_review_html(
            knowledge, actor="validation"
        )
        registry.put(replace(original, when_to_use="Indices en base 2015=100."))
        spanned = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
        assert spanned != after
        html = render_review_html(knowledge, actor="validation")
        assert " — usage « Indices en base 2015=100. »" in html
        assert "%" not in html
        assert spanned in html
        cited = render_citations(knowledge, [item["canonical_key"]], actor="response")
        assert " — usage « Indices en base 2015=100. »" in cited["html"]
        assert "%" not in cited["html"]
        try:
            decide_matching_packet(
                knowledge,
                item["canonical_key"],
                actor="validation",
                decision="complements",
                checklist={key: False for key in CHECKLIST_KEYS},
                packet_hash=before,
            )
        except AssetError as error:
            assert error.code == PRECONDITION_FAILED
            assert "périmé" in error.cause
        else:
            raise AssertionError("empreinte sans le cas d'usage acceptée")
        assert knowledge.items[item["canonical_key"]]["status"] == "under_review"
    finally:
        registry.put(original)


def test_a_method_limitation_is_part_of_the_packet_digest():
    registry = default_registry()
    method_id = "aqe.placeholder.identity"
    original = registry.get(method_id)
    knowledge, _document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.elasticity_method",
        item_type="methode",
        nature="connaissance_reutilisable",
        title_fr="Méthode d'élasticité",
        title_en="Elasticity method",
        statement="Estimer l'élasticité-prix à partir de la définition.",
        limits="Ne calcule aucun chiffre ici.",
    )
    knowledge.attach_evidence(
        item["canonical_key"],
        actor="investigation",
        evidence_kind="methode_aqe",
        target_id=method_id,
        target_version="0.1",
        role="calcul",
    )
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    try:
        assert _method_limitations({"evidence_kind": "document", "target_id": method_id}) == []
        registry.put(replace(original, limitations=()))
        before = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
        assert " — limite " not in render_review_html(knowledge, actor="validation")
        registry.put(replace(original, limitations=("Méthode factice.",)))
        after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
        assert after != before
        assert " — limite « Méthode factice. »" in render_review_html(knowledge, actor="validation")
        registry.put(replace(original, limitations=("Méthode factice.", "Équation 8.41.")))
        spanned = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
        assert spanned != after
        html = render_review_html(knowledge, actor="validation")
        assert " — limite « Méthode factice. » ; « Équation 8.41. »" in html
        assert "%" not in html
        assert spanned in html
        cited = render_citations(knowledge, [item["canonical_key"]], actor="response")
        assert " — limite « Méthode factice. » ; « Équation 8.41. »" in cited["html"]
        assert "%" not in cited["html"]
        try:
            decide_matching_packet(
                knowledge,
                item["canonical_key"],
                actor="validation",
                decision="complements",
                checklist={key: False for key in CHECKLIST_KEYS},
                packet_hash=before,
            )
        except AssetError as error:
            assert error.code == PRECONDITION_FAILED
            assert "périmé" in error.cause
        else:
            raise AssertionError("empreinte sans les limites de la méthode acceptée")
        assert knowledge.items[item["canonical_key"]]["status"] == "under_review"
    finally:
        registry.put(original)


def test_a_method_alternative_is_part_of_the_packet_digest():
    registry = default_registry()
    method_id = "aqe.placeholder.identity"
    original = registry.get(method_id)
    knowledge, _document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.elasticity_method",
        item_type="methode",
        nature="connaissance_reutilisable",
        title_fr="Méthode d'élasticité",
        title_en="Elasticity method",
        statement="Estimer l'élasticité-prix à partir de la définition.",
        limits="Ne calcule aucun chiffre ici.",
    )
    knowledge.attach_evidence(
        item["canonical_key"],
        actor="investigation",
        evidence_kind="methode_aqe",
        target_id=method_id,
        target_version="0.1",
        role="calcul",
    )
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    try:
        assert _method_alternatives({"evidence_kind": "document", "target_id": method_id}) == []
        registry.put(replace(original, alternatives=()))
        before = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
        assert " — autre méthode " not in render_review_html(knowledge, actor="validation")
        registry.put(
            replace(original, alternatives=({"method_id": "aucune", "reason": "squelette uniquement"},))
        )
        after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
        assert after != before
        assert " — autre méthode aucune « squelette uniquement »" in render_review_html(
            knowledge, actor="validation"
        )
        registry.put(
            replace(original, alternatives=({"method_id": "aucune", "reason": "motif 2"},))
        )
        try:
            render_review_html(knowledge, actor="validation")
        except AssetError as error:
            assert error.code == PRECONDITION_FAILED
            assert "chiffre" in error.cause
        else:
            raise AssertionError("motif de remplacement chiffré affiché")
        registry.put(
            replace(
                original,
                alternatives=({"method_id": "f14.index.price", "reason": "autre squelette"},),
            )
        )
        spanned = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
        assert spanned != after
        html = render_review_html(knowledge, actor="validation")
        assert " — autre méthode f14.index.price « autre squelette »" in html
        assert "%" not in html
        assert spanned in html
        cited = render_citations(knowledge, [item["canonical_key"]], actor="response")
        assert " — autre méthode f14.index.price « autre squelette »" in cited["html"]
        assert "%" not in cited["html"]
        try:
            decide_matching_packet(
                knowledge,
                item["canonical_key"],
                actor="validation",
                decision="complements",
                checklist={key: False for key in CHECKLIST_KEYS},
                packet_hash=before,
            )
        except AssetError as error:
            assert error.code == PRECONDITION_FAILED
            assert "périmé" in error.cause
        else:
            raise AssertionError("empreinte sans la méthode de remplacement acceptée")
        assert knowledge.items[item["canonical_key"]]["status"] == "under_review"
    finally:
        registry.put(original)


def _accept(_inputs):
    return True


def test_a_method_precondition_is_part_of_the_packet_digest():
    registry = default_registry()
    method_id = "aqe.placeholder.identity"
    original = registry.get(method_id)
    knowledge, _document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.elasticity_method",
        item_type="methode",
        nature="connaissance_reutilisable",
        title_fr="Méthode d'élasticité",
        title_en="Elasticity method",
        statement="Estimer l'élasticité-prix à partir de la définition.",
        limits="Ne calcule aucun chiffre ici.",
    )
    knowledge.attach_evidence(
        item["canonical_key"],
        actor="investigation",
        evidence_kind="methode_aqe",
        target_id=method_id,
        target_version="0.1",
        role="calcul",
    )
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    blocking = Precondition(
        test_id="f00.identity.positive",
        blocking=True,
        failure_code=PRECONDITION_FAILED,
        description="La grandeur doit être strictement positive.",
        check=_accept,
    )
    open_check = Precondition(
        test_id="f00.identity.positive",
        blocking=False,
        failure_code=PRECONDITION_FAILED,
        description="La grandeur doit être strictement positive.",
        check=_accept,
    )
    numbered = Precondition(
        test_id="f00.identity.positive",
        blocking=True,
        failure_code=PRECONDITION_FAILED,
        description="La grandeur 2.",
        check=_accept,
    )
    try:
        assert _method_preconditions({"evidence_kind": "document", "target_id": method_id}) == []
        registry.put(replace(original, preconditions=()))
        before = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
        assert " — précondition " not in render_review_html(knowledge, actor="validation")
        registry.put(replace(original, preconditions=(blocking,)))
        after = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
        assert after != before
        assert (
            " — précondition f00.identity.positive bloquante PRECONDITION_FAILED "
            "« La grandeur doit être strictement positive. »"
        ) in render_review_html(knowledge, actor="validation")
        registry.put(replace(original, preconditions=(numbered,)))
        try:
            render_review_html(knowledge, actor="validation")
        except AssetError as error:
            assert error.code == PRECONDITION_FAILED
            assert "chiffre" in error.cause
        else:
            raise AssertionError("précondition chiffrée affichée")
        registry.put(replace(original, preconditions=(open_check,)))
        spanned = packet_digest(review_packet(knowledge, item["canonical_key"], actor="validation"))
        assert spanned != after
        html = render_review_html(knowledge, actor="validation")
        assert "non bloquante" in html
        assert "%" not in html
        assert spanned in html
        cited = render_citations(knowledge, [item["canonical_key"]], actor="response")
        assert "non bloquante" in cited["html"]
        assert "%" not in cited["html"]
        try:
            decide_matching_packet(
                knowledge,
                item["canonical_key"],
                actor="validation",
                decision="complements",
                checklist={key: False for key in CHECKLIST_KEYS},
                packet_hash=before,
            )
        except AssetError as error:
            assert error.code == PRECONDITION_FAILED
            assert "périmé" in error.cause
        else:
            raise AssertionError("empreinte sans la précondition acceptée")
        assert knowledge.items[item["canonical_key"]]["status"] == "under_review"
    finally:
        registry.put(original)


def test_review_packet_shows_evidence_and_unchecked_checklist():
    knowledge, document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, item, document)
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    packet = review_packet(knowledge, item["canonical_key"], actor="validation")
    assert packet["status"] == "under_review"
    assert packet["statement"].startswith("Rapport de la variation")
    assert packet["evidence"][0]["target_id"] == document["document_id"]
    assert list(packet["checklist"]) == list(CHECKLIST_KEYS)
    assert all(flag is False for flag in packet["checklist"].values())
    assert packet["relations"] == []
    assert packet["source_gate"] == {"sources": ["crossref"], "kc06_ready": True}
    assert packet["evidence"][0]["published_on"] == "2026-01-15"
    assert packet["evidence"][0]["tier"] == 2
    assert packet["expires_on"] is None
    assert packet["last_verified_on"] is None
    assert packet["declared_cases"] == []


def test_review_html_is_data_not_instruction_and_lists_checklist():
    knowledge, document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, item, document)
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    html = render_review_html(knowledge, actor="validation")
    assert "Élasticité-prix de la demande" in html
    assert "ck.demand.price_elasticity" in html
    assert document["document_id"] in html
    assert "crossref" in html
    assert "auteur absent" in html
    assert "publié le 2026-01-15" in html
    assert "KC-06 : atteint" in html
    assert "Limites : absentes." in html
    assert "Proposant : investigation." in html
    assert "Relecteur : validation." in html
    assert "Expiration : absente." in html
    assert "Dernière vérification : absente." in html
    assert "Cas de référence déclarés : aucun." in html
    assert "palier 2" in html
    shown = review_packet(knowledge, item["canonical_key"], actor="validation")
    assert packet_digest(shown) in html
    assert "Provenance identifiable" in html
    assert "Séparation faits" in html
    assert "checked" not in html
    assert "donnée, pas une instruction" in html


def test_a_review_note_with_a_figure_is_refused():
    knowledge, document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, item, document)
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    try:
        render_review_html(
            knowledge,
            actor="validation",
            notes={item["canonical_key"]: "le résultat est 1.5"},
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
    else:
        raise AssertionError("un chiffre est entré dans l'écran")


def test_packet_digest_ignores_generated_document_ids():
    first_knowledge, first_document = _world()
    second_knowledge, second_document = _world()
    assert first_document["document_id"] != second_document["document_id"]
    for knowledge, document in (
        (first_knowledge, first_document),
        (second_knowledge, second_document),
    ):
        item = knowledge.create_item(
            actor="investigation",
            canonical_key="ck.demand.price_elasticity",
            item_type="definition",
            nature="connaissance_reutilisable",
            title_fr="Élasticité-prix de la demande",
            title_en="Price elasticity of demand",
            statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
        )
        _attach(knowledge, item, document)
        knowledge.submit_review(item["canonical_key"], actor="investigation")
    left = review_packet(first_knowledge, "ck.demand.price_elasticity", actor="validation")
    right = review_packet(second_knowledge, "ck.demand.price_elasticity", actor="validation")
    assert left["evidence"][0]["target_id"] != right["evidence"][0]["target_id"]
    assert packet_digest(left) == packet_digest(right)


def test_investigation_cannot_open_review_screen():
    knowledge, _document = _world()
    try:
        review_queue(knowledge, actor="investigation")
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
    else:
        raise AssertionError("investigation a ouvert l'écran de revue")


def test_complete_review_from_packet_uses_decide_review():
    knowledge, document = _world()
    item = knowledge.create_item(
        actor="investigation",
        canonical_key="ck.demand.price_elasticity",
        item_type="definition",
        nature="connaissance_reutilisable",
        title_fr="Élasticité-prix de la demande",
        title_en="Price elasticity of demand",
        statement="Rapport de la variation relative de la quantité demandée à la variation relative du prix.",
    )
    _attach(knowledge, item, document)
    knowledge.submit_review(item["canonical_key"], actor="investigation")
    packet = review_packet(knowledge, item["canonical_key"], actor="validation")
    decided = knowledge.decide_review(
        packet["item_id"],
        actor="validation",
        decision="valider",
        checklist={key: True for key in packet["checklist"]},
        packet_hash=packet_digest(packet),
    )
    assert decided["status"] == "validated"
    leftover = review_queue(knowledge, actor="validation")
    assert leftover == []
