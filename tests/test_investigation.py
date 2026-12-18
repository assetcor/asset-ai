from datetime import date, datetime, timezone

from asset_ia.akb.knowledge.store import CoreKnowledge
from asset_ia.akb.library.catalog import register_first_sources
from asset_ia.akb.library.ingest import ingest_native_pdf
from asset_ia.akb.library.store import ResearchLibrary
from asset_ia.akb.library.structure import structure_version
from asset_ia.clock import Clock
from asset_ia.envelope import build_envelope
from asset_ia.errors import OUT_OF_DOMAIN, PRECONDITION_FAILED, AssetError
from asset_ia.governance import Governance
from asset_ia.ids import new_object_id
from asset_ia.loop import AssetIA
from asset_ia.messages import build_message
from test_library_pdf import render_pdf
from test_library_studies import _envelope, _payload


START = datetime(2026, 11, 17, 12, 0, tzinfo=timezone.utc)


def _world(tmp_path):
    gov = Governance(Clock(START))
    register_first_sources(gov)
    library = ResearchLibrary(gov, files_root=tmp_path)
    knowledge = CoreKnowledge(gov, library=library)
    return AssetIA(library=library, knowledge=knowledge)


def _doc(library, title):
    stored = ingest_native_pdf(
        library,
        pdf_bytes=render_pdf(f"1. Results\n{title}\n"),
        actor="source_adapter",
        source_id="crossref",
        title=title,
        language="fr",
        published_on=date(2026, 1, 15),
        version_published_on=date(2026, 1, 15),
        license_class="libre",
        doc_type="article_revu",
        authors=["Fixture Author"],
    )
    structure_version(library, stored["current_version_id"], actor="source_adapter")
    return stored


def _msg(system, message_type, payload):
    return build_message(
        message_type=message_type,
        message_id=new_object_id("msg-", now=system.clock.now()),
        task_id=new_object_id("task-", now=system.clock.now()),
        sent_at="2026-11-17T12:00:00Z",
        sender="investigation",
        payload=payload,
    )


def _plan_payload():
    return {
        "question": "effet des taux directeurs",
        "objective": "mesurer un effet",
        "sources": ["crossref"],
        "terms": ["taux directeurs", "investissement"],
        "inclusion": "études sectorielles datées",
        "exclusion": "billets d'opinion",
        "contradiction": {
            "query": "taux directeurs sans effet sur l'investissement",
            "sources": ["crossref"],
        },
    }


def test_plan_without_contradiction_is_refused(tmp_path):
    system = _world(tmp_path)
    payload = _plan_payload()
    payload["contradiction"] = {}
    try:
        system.handle(_msg(system, "investigation.plan.create", payload))
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "contradictoire" in error.cause.lower()
    else:
        raise AssertionError("plan sans volet contradictoire accepté")


def test_parcours_c_plan_study_relation_and_candidate(tmp_path):
    system = _world(tmp_path)
    supporting = _doc(system.library, "effet des taux directeurs")
    contrary = _doc(system.library, "taux sans effet")
    plan_reply = system.handle(_msg(system, "investigation.plan.create", _plan_payload()))
    plan_id = plan_reply["payload"]["object_id"]
    assert plan_id.startswith("ipl-")
    passage_id = system.library.documents[supporting["document_id"]]["passages"][0]
    study_payload = _payload(
        supporting,
        passage_id,
        envelopes=[_envelope(supporting["document_id"])],
        results={"value": "1.5", "unit": "%"},
    )
    study_payload["evidence"]["plan_id"] = plan_id
    complete = system.handle(
        _msg(
            system,
            "investigation.complete",
            {
                "plan_id": plan_id,
                "study": study_payload,
                "relations": [
                    {
                        "from_id": supporting["document_id"],
                        "to_id": contrary["document_id"],
                        "relation": "contradicts",
                        "note": "Une étude ne trouve pas d'effet, l'autre en trouve un.",
                        "question": "effet des taux directeurs",
                        "causes": {
                            "periode": "meme periode",
                            "donnees": "echantillons distincts",
                            "definitions": "",
                            "methode": "specifications distinctes",
                            "population": "",
                        },
                        "passages": [
                            {
                                "passage_id": passage_id,
                                "quote": "effet des taux directeurs",
                            }
                        ],
                    }
                ],
                "fiches": [
                    {
                        "canonical_key": "ck.rates.policy_rate_limit",
                        "item_type": "limite",
                        "nature": "connaissance_reutilisable",
                        "title_fr": "Limite de lecture des taux",
                        "title_en": "Policy rate reading limit",
                        "statement": "Un effet estimé sur un secteur n'est pas une loi générale.",
                        "limits": "Périmètre sectoriel ; pas de causalité établie.",
                    }
                ],
            },
        )
    )
    study_id = complete["payload"]["object_id"]
    assert study_id.startswith("int-")
    assert system.library.studies[study_id]["validation_status"] == "terminee"
    assert any(row["relation"] == "contradicts" for row in system.library.relations.values())
    fiche = system.knowledge.items["ck.rates.policy_rate_limit"]
    assert fiche["status"] == "candidate"
    assert any(
        row["evidence_kind"] == "etude_interne" for row in system.knowledge.evidence.values()
    )


def test_synthese_candidate_stays_out_of_wave_1(tmp_path):
    system = _world(tmp_path)
    stored = _doc(system.library, "effet des taux directeurs")
    plan_id = system.handle(_msg(system, "investigation.plan.create", _plan_payload()))[
        "payload"
    ]["object_id"]
    passage_id = system.library.documents[stored["document_id"]]["passages"][0]
    study_payload = _payload(
        stored,
        passage_id,
        envelopes=[_envelope(stored["document_id"])],
        results={"value": "1.5", "unit": "%"},
    )
    try:
        system.handle(
            _msg(
                system,
                "investigation.complete",
                {
                    "plan_id": plan_id,
                    "study": study_payload,
                    "fiches": [
                        {
                            "canonical_key": "ck.rates.policy_rate_synthesis",
                            "item_type": "synthese",
                            "nature": "resultat",
                            "title_fr": "Synthèse taux",
                            "title_en": "Rate synthesis",
                            "statement": "Synthèse hors vague 1.",
                            "limits": "Hors vague 1.",
                            "scope": {"period": "2020-2026"},
                        }
                    ],
                },
            )
        )
    except AssetError as error:
        assert error.code == OUT_OF_DOMAIN
    else:
        raise AssertionError("fiche synthèse vague 1 acceptée")


def test_study_without_counter_search_is_refused(tmp_path):
    system = _world(tmp_path)
    stored = _doc(system.library, "effet des taux directeurs")
    passage_id = system.library.documents[stored["document_id"]]["passages"][0]
    payload = _payload(
        stored,
        passage_id,
        envelopes=[_envelope(stored["document_id"])],
        results={"value": "1.5", "unit": "%"},
    )
    payload["evidence"]["counter_arguments"] = []
    try:
        system.handle(_msg(system, "library.study.register", payload))
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
        assert "LB-21" in error.cause
    else:
        raise AssertionError("étude sans recherche contradictoire acceptée")
