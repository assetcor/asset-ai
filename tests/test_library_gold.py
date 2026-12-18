from datetime import date, datetime, timezone
from pathlib import Path

from asset_ia.akb.library.catalog import register_first_sources
from asset_ia.akb.library.gold import CORPUS_SIZE, QUESTION_COUNT, corpus
from asset_ia.akb.library.metrics import (
    citation_accuracy,
    coverage,
    duplicate_rate,
    recall_at_k,
    seed_gold,
)
from asset_ia.akb.library.store import ResearchLibrary
from asset_ia.clock import Clock
from asset_ia.contracts import validate
from asset_ia.governance import Governance
from test_library_pdf import render_pdf


def _library(tmp_path: Path) -> ResearchLibrary:
    gov = Governance(Clock(datetime(2026, 11, 17, 12, 0, tzinfo=timezone.utc)))
    register_first_sources(gov)
    return ResearchLibrary(gov, files_root=tmp_path)


def test_gold_corpus_size_and_bilingual_split():
    gold = corpus()
    assert len(gold["documents"]) == CORPUS_SIZE == 30
    assert len(gold["questions"]) == QUESTION_COUNT == 30
    languages = {item["language"] for item in gold["documents"]}
    assert languages == {"fr", "en"}
    q_langs = {item["language"] for item in gold["questions"]}
    assert q_langs == {"fr", "en"}
    assert sum(1 for item in gold["questions"] if item["language"] == "fr") == 15
    assert sum(1 for item in gold["questions"] if item["language"] == "en") == 15
    for question in gold["questions"]:
        validate("library_gold_question.v1.json", question)


def test_recall_at_k_finds_expected_documents(tmp_path):
    lib = _library(tmp_path)
    gold = corpus()
    keyed = seed_gold(lib, gold, render=render_pdf)
    measured = recall_at_k(lib, gold["questions"], keyed, k=5)
    assert measured["expected"] == 30
    assert measured["found"] == 30
    assert measured["recall"] == "1"


def test_citation_accuracy_is_complete(tmp_path):
    lib = _library(tmp_path)
    gold = corpus()
    keyed = seed_gold(lib, gold, render=render_pdf)
    measured = citation_accuracy(lib, gold["questions"], keyed)
    assert measured["expected"] == 30
    assert measured["found"] == 30
    assert measured["accuracy"] == "1"


def test_duplicate_rate_is_zero(tmp_path):
    lib = _library(tmp_path)
    keyed = seed_gold(lib, corpus(), render=render_pdf)
    measured = duplicate_rate(lib)
    assert measured["documents"] == 30
    assert measured["duplicates"] == 0
    first = corpus()["documents"][0]
    from asset_ia.akb.library.ingest import ingest_native_pdf
    from asset_ia.errors import PRECONDITION_FAILED, AssetError

    try:
        ingest_native_pdf(
            lib,
            pdf_bytes=render_pdf(first["body"]),
            actor="source_adapter",
            source_id="crossref",
            title="dup",
            language=first["language"],
            published_on=date(2020, 1, 15),
            version_published_on=date(2020, 1, 15),
            license_class="libre",
            doc_type="article_revu",
        )
    except AssetError as error:
        assert error.code == PRECONDITION_FAILED
    else:
        raise AssertionError("doublon de corpus accepté")
    assert len(keyed) == 30
    assert duplicate_rate(lib)["duplicates"] == 0


def test_coverage_reports_t1_gap(tmp_path):
    lib = _library(tmp_path)
    seed_gold(lib, corpus(), render=render_pdf)
    measured = coverage(lib)
    assert measured["by_theme"]["macro"] == 10
    assert measured["by_theme"]["secteur"] == 10
    assert measured["by_theme"]["entreprise"] == 10
    assert measured["by_language"]["fr"] == 15
    assert measured["by_language"]["en"] == 15
    assert measured["by_tier"]["2"] == 30
    assert "1" in measured["gaps"]["tier"]
