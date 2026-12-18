"""Parcours C — brouillon de test. Exemple du guide, pas un rapport client."""

from __future__ import annotations

from datetime import date

from asset_ia.akb.library.ingest import ingest_native_pdf
from asset_ia.akb.library.structure import structure_version
from asset_ia.clock import iso_utc
from asset_ia.ids import new_object_id
from asset_ia.messages import build_message
from asset_ia.product.gaps import load_theme
from asset_ia.product.pdf import render_pdf

GUIDE_QUESTION = (
    "Rapport sur l'effet d'une hausse des taux directeurs sur l'investissement "
    "des entreprises d'un secteur."
)
CONTRADICTION = "taux directeurs sans effet sur l'investissement"
FICHE_KEY = "ck.s93.policy_rate_limit"
SOURCE_ID = "fixture_s93"
SERIES_REF = "INVEST.TEST"
QUOTE_SUPPORT = "taux directeurs et investissement"
QUOTE_CONTRA = "absence d effet sur l investissement"


def run_draft(system) -> dict:
    anomalies = [
        "premium_no_model",
        "no_live_http",
        "no_causal_estimate",
        "candidate_not_fact",
        "human_review_pending",
    ]
    if load_theme().get("family") is None:
        anomalies.append("theme_undecided")
    now = system.clock.now()
    task_id = new_object_id("task-", now=now)
    framed = _handle(
        system,
        task_id,
        "orchestrator.task.create",
        "interface",
        {
            "mode": "premium",
            "parcours": "C",
            "question": GUIDE_QUESTION,
        },
    )
    if (framed["payload"].get("coverage") or {}).get("hits") == 0:
        anomalies.append("coverage_empty")
    plan = _handle(
        system,
        task_id,
        "investigation.plan.create",
        "investigation",
        {
            "question": GUIDE_QUESTION,
            "objective": "Exemple du guide : tester le parcours C, sans effet causal.",
            "sources": ["crossref"],
            "terms": ["taux directeurs", "investissement"],
            "inclusion": "documents de test etendus T1",
            "exclusion": "conseil d'investissement",
            "contradiction": {"query": CONTRADICTION, "sources": ["crossref"]},
        },
    )
    plan_id = plan["payload"]["object_id"]
    supporting = _document(system, QUOTE_SUPPORT)
    contrary = _document(system, QUOTE_CONTRA)
    passage_id = system.library.documents[supporting["document_id"]]["passages"][0]
    contrary_passage = system.library.documents[contrary["document_id"]]["passages"][0]
    _ensure_source(system)
    as_of = iso_utc(now)
    snap = _handle(
        system,
        task_id,
        "sourcedata.dataset.request",
        "source_data",
        {
            "source_id": SOURCE_ID,
            "series_ref": SERIES_REF,
            "unit": "1",
            "as_of": as_of,
            "observations": [
                {"period": "2026-11-14", "value": "10"},
                {"period": "2026-11-15", "value": "11"},
                {"period": "2026-11-16", "value": "12"},
                {"period": "2026-11-17", "value": "13"},
                {"period": "2026-11-18", "value": "14"},
            ],
            "quality": {"gaps": [], "breaks": [], "treatments": []},
        },
    )
    snapshot = snap["payload"]["snapshot"]
    computed = _handle(
        system,
        task_id,
        "aqe.compute.request",
        "aqe",
        {
            "method_id": "f10.describe.quantile",
            "inputs": {
                "object_id": snapshot["snapshot_id"],
                "as_of": as_of,
                "values": ["10", "11", "12", "13", "14"],
                "missing_policy": "refuse",
                "quantile_type": "7",
                "probability": "0.5",
                "unit": "1",
            },
        },
    )
    envelope = computed["payload"]["envelope"]
    if "error" in envelope:
        raise RuntimeError(envelope["error"])
    value = envelope["result"]["value"]
    unit = envelope["result"]["unit"]
    complete = _handle(
        system,
        task_id,
        "investigation.complete",
        "investigation",
        {
            "plan_id": plan_id,
            "study": {
                "question": GUIDE_QUESTION,
                "objective": "Exemple du guide : tester le parcours C, sans effet causal.",
                "period_studied": {"start": "2026-11-14", "end": "2026-11-18"},
                "producer": "investigation",
                "sources_used": [
                    {
                        "document_id": supporting["document_id"],
                        "version_id": supporting["current_version_id"],
                    }
                ],
                "methods": [
                    {"method_id": "f10.describe.quantile", "method_version": "0.1"}
                ],
                "aqe_envelopes": [envelope],
                "results": {"value": value, "unit": unit},
                "limits": (
                    "Jeu de test ; quantile d'une serie etiquetee INVEST.TEST ; "
                    "pas une estimation de l'effet des taux ; pas un conseil (A-08)."
                ),
                "uncertainties": {"note": "fixture S9.3"},
                "evidence": {
                    "plan_date": now.date().isoformat(),
                    "sources_queried": [{"source_id": "crossref", "query": "taux", "hits": 2}],
                    "kept_documents": [
                        {
                            "document_id": supporting["document_id"],
                            "version_id": supporting["current_version_id"],
                        }
                    ],
                    "discarded_documents": [],
                    "passages_used": [{"passage_id": passage_id}],
                    "tables_used": [],
                    "reproducibility": {
                        "code_version": "s93",
                        "seeds": [],
                        "dataset_versions": [snapshot["snapshot_id"]],
                    },
                    "counter_arguments": [{"query": CONTRADICTION, "hits": 1}],
                },
            },
            "relations": [
                {
                    "from_id": supporting["document_id"],
                    "to_id": contrary["document_id"],
                    "relation": "contradicts",
                    "note": "Un texte de test affirme un lien, l'autre l'absence d'effet.",
                    "question": GUIDE_QUESTION,
                    "causes": {
                        "periode": "meme periode de test",
                        "donnees": "documents distincts",
                        "definitions": "",
                        "methode": "pas d'estimation causale",
                        "population": "",
                    },
                    "passages": [
                        {"passage_id": passage_id, "quote": QUOTE_SUPPORT},
                        {"passage_id": contrary_passage, "quote": QUOTE_CONTRA},
                    ],
                }
            ],
            "fiches": [
                {
                    "canonical_key": FICHE_KEY,
                    "item_type": "limite",
                    "nature": "connaissance_reutilisable",
                    "title_fr": "Limite : pas d'effet causal des taux dans ce brouillon",
                    "title_en": "Limit: no causal rate effect in this draft",
                    "statement": (
                        "Ce brouillon de test ne mesure pas l'effet d'une hausse des taux "
                        "sur l'investissement. La fiche reste candidate."
                    ),
                    "limits": "Exemple du guide ; pas un secteur reel ; A-08.",
                }
            ],
        },
    )
    envelope_check = _handle(
        system,
        task_id,
        "validation.check.request",
        "validation",
        {"envelope": envelope, "controls": ["ENVELOPE"]},
    )
    citation_check = _handle(
        system,
        task_id,
        "validation.check.request",
        "validation",
        {
            "citation": {"passage_id": passage_id, "quote": QUOTE_SUPPORT},
            "controls": ["CK-LB-09", "CK-LB-10", "T-LB-12"],
        },
    )
    item_check = _handle(
        system,
        task_id,
        "validation.check.request",
        "validation",
        {"item_id": FICHE_KEY, "controls": ["KC-05"]},
    )
    rendered = _handle(
        system,
        task_id,
        "response.render.request",
        "response",
        {
            "citations": [FICHE_KEY],
            "template": "quantitative",
            "envelopes": [envelope],
            "claims": [value],
        },
    )
    payload = rendered["payload"]
    return {
        "question": GUIDE_QUESTION,
        "task_id": task_id,
        "plan_id": plan_id,
        "study_id": complete["payload"]["object_id"],
        "fiche_key": FICHE_KEY,
        "envelope": envelope,
        "html": payload["html"],
        "figures": payload["figures"],
        "claims": [value],
        "anomalies": anomalies,
        "checks": [
            envelope_check["payload"],
            citation_check["payload"],
            item_check["payload"],
        ],
    }


def _handle(system, task_id: str, message_type: str, sender: str, payload: dict) -> dict:
    now = system.clock.now()
    return system.handle(
        build_message(
            message_type=message_type,
            message_id=new_object_id("msg-", now=now),
            task_id=task_id,
            sent_at=iso_utc(now),
            sender=sender,
            payload=payload,
        )
    )


def _document(system, text: str) -> dict:
    stored = ingest_native_pdf(
        system.library,
        pdf_bytes=render_pdf(text),
        actor="source_adapter",
        source_id="crossref",
        title=text,
        language="fr",
        published_on=date(2026, 11, 1),
        version_published_on=date(2026, 11, 1),
        license_class="libre",
        doc_type="article_revu",
        authors=["Fixture Author"],
    )
    structure_version(system.library, stored["current_version_id"], actor="source_adapter")
    return stored


def _ensure_source(system) -> None:
    gov = system.governance
    if SOURCE_ID in gov.sources:
        return
    gov.register_source(
        actor="orchestrator",
        source_id=SOURCE_ID,
        name="Fixture parcours C",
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
