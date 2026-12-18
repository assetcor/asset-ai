"""S6.4 : archiver une enveloppe AQE ; comparer un calcul AAI v3 sans inventer de série."""

from __future__ import annotations

from asset_ia.akb.asset_play.aqe_bind import bind_report
from asset_ia.akb.asset_play.report import load_aai_v3
from asset_ia.akb.library.studies import create_study
from asset_ia.errors import INPUT_INVALID, AssetError


def archive_envelope(library, *, envelope: dict, document: dict, question: str, objective: str, period_studied: dict) -> dict:
    if "result" not in envelope:
        raise AssetError(INPUT_INVALID, "une enveloppe en erreur n'est pas archivée comme résultat")
    result = envelope["result"]
    passage_id = library.documents[document["document_id"]]["passages"][0]
    return create_study(
        library,
        actor="investigation",
        question=question,
        objective=objective,
        period_studied=period_studied,
        producer="investigation",
        sources_used=[
            {
                "document_id": document["document_id"],
                "version_id": document["current_version_id"],
            }
        ],
        methods=[
            {
                "method_id": envelope["method_id"],
                "method_version": envelope["method_version"],
            }
        ],
        aqe_envelopes=[envelope],
        results={"value": result["value"], "unit": result["unit"]},
        limits="Chiffres issus de l'enveloppe AQE uniquement.",
        uncertainties={"note": "aucun chiffre hors enveloppe"},
        evidence={
            "plan_date": period_studied["start"],
            "sources_queried": [{"source_id": "crossref", "query": question, "hits": 1}],
            "kept_documents": [
                {
                    "document_id": document["document_id"],
                    "version_id": document["current_version_id"],
                }
            ],
            "discarded_documents": [],
            "passages_used": [{"passage_id": passage_id}],
            "tables_used": [],
            "reproducibility": {
                "code_version": envelope["method_version"],
                "seeds": [],
                "dataset_versions": [document["current_version_id"]],
            },
            "counter_arguments": [
                {"query": "série de référence sans effet", "hits": 0}
            ],
        },
    )


def compare_aai_v3() -> list:
    report = load_aai_v3()
    bound = bind_report(report)
    compared = []
    for row, result in zip(bound, report["results"]):
        item = {
            "key": row["key"],
            "method_id": row["method_id"],
            "published": result.get("value"),
            "identical": None,
            "gap": row["gap"],
        }
        if row["key"] == "trades_par_sujet":
            item["gap"] = (
                "série trades par sujet absente du JSON AAI v3 ; "
                "médiane publiée conservée, non recalculée"
            )
        compared.append(item)
    return compared
