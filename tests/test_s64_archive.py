from datetime import date, datetime, timezone

from asset_ia.akb.asset_play.migrate import compare_aai_v3, archive_envelope
from asset_ia.akb.library.catalog import register_first_sources
from asset_ia.akb.library.ingest import ingest_native_pdf
from asset_ia.akb.library.store import ResearchLibrary
from asset_ia.akb.library.structure import structure_version
from asset_ia.aqe.engine import Engine
from asset_ia.clock import Clock
from asset_ia.governance import Governance
from test_library_pdf import render_pdf


def _library(tmp_path):
    gov = Governance(Clock(datetime(2026, 11, 17, 12, 0, tzinfo=timezone.utc)))
    register_first_sources(gov)
    return ResearchLibrary(gov, files_root=tmp_path)


def _seed_doc(lib):
    stored = ingest_native_pdf(
        lib,
        pdf_bytes=render_pdf("1. Results\nquantile de reference\n"),
        actor="source_adapter",
        source_id="crossref",
        title="Fixture S6.4",
        language="fr",
        published_on=date(2026, 1, 15),
        version_published_on=date(2026, 1, 15),
        license_class="libre",
        doc_type="article_revu",
        authors=["Fixture Author"],
    )
    structure_version(lib, stored["current_version_id"], actor="source_adapter")
    return stored


def test_archive_stores_engine_envelope(tmp_path):
    lib = _library(tmp_path)
    stored = _seed_doc(lib)
    envelope = Engine().compute(
        method_id="f10.describe.quantile",
        task_id="task-0041",
        inputs={
            "object_id": stored["document_id"],
            "as_of": "2026-11-16T00:00:00Z",
            "values": ["1", "2", "3", "4"],
            "missing_policy": "refuse",
            "probability": "0.5",
            "quantile_type": "7",
            "unit": "1",
        },
    )
    study = archive_envelope(
        lib,
        envelope=envelope,
        document=stored,
        question="médiane Hyndman-Fan type 7 sur la série de référence",
        objective="archiver l'enveloppe AQE",
        period_studied={"start": "2026-01-01", "end": "2026-12-31"},
    )
    assert study["aqe_envelopes"][0]["run_id"] == envelope["run_id"]
    assert study["results"]["value"] == envelope["result"]["value"]
    assert study["results"]["value"] == "2.5"


def test_aai_v3_trades_median_is_not_recomputed_without_series():
    compared = compare_aai_v3()
    row = [item for item in compared if item["key"] == "trades_par_sujet"][0]
    assert row["method_id"] == "f10.describe.quantile"
    assert row["published"]["median"] == 9
    assert row["identical"] is None
    assert "série" in row["gap"].lower()
