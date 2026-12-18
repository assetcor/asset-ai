import hashlib
from datetime import datetime, timezone
from pathlib import Path

import pytest

from asset_ia.aqe.registry import default_registry
from asset_ia.akb.knowledge.retrieve import get_item
from asset_ia.akb.knowledge.review import (
    decide_matching_packet,
    packet_digest,
    review_packet,
    review_queue,
)
from asset_ia.akb.knowledge.vocab import CHECKLIST_KEYS
from asset_ia.akb.library.catalog import register_institutional_sources
from asset_ia.clock import Clock
from asset_ia.errors import PRECONDITION_FAILED, AssetError
from asset_ia.governance import Governance
from asset_ia.source_data.store import SourceData
from asset_ia.product.hicp_import import DIFFERENTIAL
from asset_ia.response.cite import render_citations
from asset_ia.product.hicp_manual import ANNUAL_CONTRIBUTION_EXCERPT
from asset_ia.product.hicp_pilot import (
    DATED_KEY,
    build_pilot_candidates,
    pilot_review_decision_message,
    pilot_review_decision_payload,
    pilot_review_index,
    run_pilot_surveillance,
    run_pilot_surveillance_tick,
)
from tests.test_library_pdf import render_pdf


def test_the_pilot_stays_candidate_and_keeps_the_dated_fiche_out(tmp_path: Path):
    pinned = tmp_path / "sd" / "controle_differentiel_2026-11-25.json"
    pinned.parent.mkdir()
    pinned.write_text('{"formula":"ribe_8_42"}\n', encoding="utf-8")
    digest = hashlib.sha256(pinned.read_bytes()).hexdigest()
    DIFFERENTIAL_COPY = {"path": DIFFERENTIAL["path"], "hash": digest}
    governance = Governance(Clock(datetime(2026, 11, 25, 9, 0, tzinfo=timezone.utc)))
    # Temporarily the real DIFFERENTIAL hash will not match the fixture file.
    # build_pilot_candidates reads DIFFERENTIAL from import; override via monkeypatch.
    import asset_ia.product.hicp_pilot as pilot

    original = pilot.DIFFERENTIAL
    pins = pilot.RELEASE_PINS
    snapshots = pilot.SNAPSHOT_PINS
    documents = pilot.DOCUMENT_PINS
    pilot.DIFFERENTIAL = DIFFERENTIAL_COPY
    pilot.RELEASE_PINS = ()
    pilot.SNAPSHOT_PINS = ()
    pilot.DOCUMENT_PINS = ()
    try:
        status = build_pilot_candidates(governance, corpus_root=tmp_path)
    finally:
        pilot.DIFFERENTIAL = original
        pilot.RELEASE_PINS = pins
        pilot.SNAPSHOT_PINS = snapshots
        pilot.DOCUMENT_PINS = documents
    assert status["publishable"] is False
    assert status["fiches_validated"] == []
    from asset_ia.contracts import validate

    validate("knowledge_snapshot.v1.json", status["knowledge_metrics"])
    assert isinstance(status["knowledge_metrics"]["revalidation_queue"], list)
    assert status["knowledge_metrics"]["revalidation_open"] >= 0
    assert status["october_2026"] == "exclu"
    assert DATED_KEY not in status["candidates"]
    assert status["blocked"] == [
        {"canonical_key": DATED_KEY, "block": "expires_on absent"}
    ]
    assert status["differential"]["hash"] == digest
    assert len(status["review_packets"]) >= 1
    assert all(
        row["packet_hash"] == status["review_digests"][row["canonical_key"]]
        for row in status["review_packets"]
    )
    assert "ck.inflation.contribution_to_hicp" in status["in_review"]
    assert "ck.inflation.no_causality" in status["candidates"]
    assert status["knowledge"].items["ck.inflation.contribution_to_hicp"]["status"] == "under_review"
    assert status["knowledge"].items["ck.inflation.contribution_to_hicp"]["reviewer"] == "validation"
    assert all(row["evidence"] == [] for row in status["theme_only"])
    coverage = {row["canonical_key"]: row for row in status["coverage"]}
    assert coverage["ck.inflation.no_causality"]["evidence_count"] == 0
    assert coverage["ck.inflation.no_causality"]["kc06_ready"] is False
    assert coverage["ck.inflation.no_causality"]["status"] == "candidate"
    assert coverage["ck.inflation.hicp_euro_area"]["evidence_count"] == 0
    assert coverage["ck.inflation.contribution_to_hicp"]["kc06_ready"] is True
    assert coverage["ck.inflation.contribution_to_hicp"]["status"] == "under_review"
    assert " checked" not in status["review_html"]
    assert DATED_KEY not in status["review_html"]
    assert "ck.inflation.contribution_to_hicp" in status["review_html"]
    assert status["review_html"].count('type="checkbox">') == 8 * 7
    assert status["served_as_validated"] == []
    assert status["calculation"] == {
        "method_id": "f14.hicp.annual_contribution",
        "passed": True,
        "status_at_run": "under_review",
        "marked_unvalidated": True,
    }
    assert "result" not in status["calculation"]
    assert status["relations_linked"] == 7
    kinds = {row["relation"] for row in status["knowledge"].relations.values()}
    assert kinds == {"uses", "supports"}
    read = get_item(status["knowledge"], "ck.inflation.contribution_to_hicp", actor="validation")
    assert {
        "relation": "uses",
        "direction": "vers",
        "other": "ck.inflation.hicp_euro_area",
        "resolved": False,
        "version": "v1.0",
        "status": status["knowledge"].items["ck.inflation.hicp_euro_area"]["status"],
        "linked_level": "leger",
        "linked_item_type": "definition",
        "linked_title_fr": "IPCH zone euro",
        "linked_title_en": "Euro area HICP",
        "linked_statement": (
            "L'IPCH mesure l'évolution des prix à la consommation dans la zone euro "
            "(composition évolutive EA20/EA21), selon la méthodologie Eurostat."
        ),
        "linked_aliases": [
            {"language": "en", "alias": "Euro area HICP", "kind": "traduction"},
            {"language": "fr", "alias": "IPCH zone euro", "kind": "canonique"},
        ],
        "linked_created_at": "2026-11-25T09:00:00Z",
        "linked_source_gate": {"sources": [], "kc06_ready": False},
        "linked_limits": "Définition ; pas une prévision ; pas de causalité.",
    } in read["relations"]
    method_proof = next(row for row in read["evidence"] if row["evidence_kind"] == "methode_aqe")
    assert method_proof["source_id"] is None
    assert method_proof["authors"] == []
    assert method_proof["published_on"] is None
    assert method_proof["tier"] is None
    assert method_proof["target_version"] == "0.1"
    assert "version 0.1" in status["review_html"]
    assert read["controls"]
    assert all(row["hash"] in status["review_html"] for row in read["controls"])
    definition = get_item(status["knowledge"], "ck.inflation.hicp_euro_area", actor="validation")
    assert definition["controls"] == []
    shown = packet_digest(
        review_packet(status["knowledge"], read["canonical_key"], actor="validation")
    )
    assert read["packet_digest"] == shown
    assert shown in status["review_html"]
    cited = render_citations(
        status["knowledge"],
        ["ck.inflation.contribution_to_hicp"],
        actor="response",
    )
    assert cited["citations"][0]["as_fact"] is False
    assert "non validée" in cited["html"]
    assert cited["citations"][0]["packet_digest"] == shown
    assert shown in cited["html"]
    assert "dépendance non résolue" in cited["html"]
    assert "ck.inflation.hicp_euro_area" in cited["html"]
    definition_cited = render_citations(
        status["knowledge"],
        ["ck.inflation.hicp_euro_area"],
        actor="response",
    )
    assert definition_cited["citations"][0]["as_fact"] is False
    assert "non validée" in definition_cited["html"]
    assert "uses depuis ck.inflation.contribution_to_hicp" in definition_cited["html"]
    assert definition_cited["citations"][0]["status"] != "validated"
    assert read["source_gate"]["kc06_ready"] is True
    assert definition["source_gate"] == {"sources": [], "kc06_ready": False}
    assert read["validation_level"] == "standard"
    assert read["proposer"] == "investigation"
    assert read["reviewer"] == "validation"
    assert definition["validation_level"] == "leger"
    assert definition["reviewer"] is None
    assert read["status"] != "validated"
    assert definition["status"] != "validated"
    assert "source absente" in status["review_html"]
    assert "KC-06 : atteint" in status["review_html"]
    assert "KC-06 : non atteint" in status["review_html"]
    assert "Limites : Pas de soustraction improvisée." in status["review_html"]
    assert "Relecteur : validation." in status["review_html"]
    assert "Relecteur : non désigné." in status["review_html"]
    assert "Expiration : absente." in status["review_html"]
    assert "aqe/tests/golden/f14.hicp.annual_contribution.json" in status["review_html"]
    assert "-0.03027453669767919928219119600" not in status["review_html"]
    assert "Cas de référence rejoué : passé. Exécution marquée non validée." in status["review_html"]
    assert "Hors file : une fiche parametre_date, expires_on absent." in status["review_html"]
    assert status["review_html"].count("dépendance non résolue") == 1
    assert "Preuves contraires" not in status["review_html"]
    payload = status["knowledge"].versions[
        status["knowledge"].items["ck.inflation.contribution_to_hicp"]["current_version_id"]
    ]["type_payload"]
    assert payload["differential"]["hash"] in status["review_html"]
    assert payload["golden_tests"][0]["hash"] in status["review_html"]
    assert status["review_order"][0] == "ck.inflation.contribution_to_hicp"
    assert status["review_order"][-1] == "ck.inflation.hicp_euro_area"
    assert "ck.inflation.no_causality" in status["review_order"]
    assert status["review_order"].index("ck.inflation.contribution_to_hicp") < status["review_order"].index(
        "ck.inflation.no_causality"
    )
    method = "ck.inflation.contribution_to_hicp"
    digest = status["review_digests"][method]
    assert digest in status["review_html"]
    knowledge = status["knowledge"]
    for actor, checklist, packet_hash in (
        ("investigation", {key: True for key in CHECKLIST_KEYS}, digest),
        ("validation", {key: False for key in CHECKLIST_KEYS}, digest),
        ("validation", {key: True for key in CHECKLIST_KEYS}, "0" * 64),
    ):
        with pytest.raises(AssetError) as error:
            decide_matching_packet(
                knowledge,
                method,
                actor=actor,
                decision="valider",
                checklist=checklist,
                packet_hash=packet_hash,
            )
        assert error.value.code == PRECONDITION_FAILED
        assert knowledge.items[method]["status"] == "under_review"
    assert "uses vers ck.inflation.hicp_euro_area" in status["review_html"]
    assert "supports depuis ck.inflation.no_causality" in status["review_html"]


def test_a_changed_differential_blocks_the_pilot_status(tmp_path: Path):
    pinned = tmp_path / "sd" / "controle_differentiel_2026-11-25.json"
    pinned.parent.mkdir()
    pinned.write_text('{"formula":"ribe_8_42"}\n', encoding="utf-8")
    import asset_ia.product.hicp_pilot as pilot

    original = pilot.DIFFERENTIAL
    pins = pilot.RELEASE_PINS
    snapshots = pilot.SNAPSHOT_PINS
    documents = pilot.DOCUMENT_PINS
    pilot.DIFFERENTIAL = {
        "path": DIFFERENTIAL["path"],
        "hash": "0" * 64,
    }
    pilot.RELEASE_PINS = ()
    pilot.SNAPSHOT_PINS = ()
    pilot.DOCUMENT_PINS = ()
    try:
        with pytest.raises(AssetError) as error:
            build_pilot_candidates(
                Governance(Clock(datetime(2026, 11, 25, 9, 0, tzinfo=timezone.utc))),
                corpus_root=tmp_path,
            )
    finally:
        pilot.DIFFERENTIAL = original
        pilot.RELEASE_PINS = pins
        pilot.SNAPSHOT_PINS = snapshots
        pilot.DOCUMENT_PINS = documents
    assert error.value.code == PRECONDITION_FAILED


def test_pinned_releases_are_relinked_and_a_bad_hash_is_refused(tmp_path: Path):
    pinned = tmp_path / "sd" / "controle_differentiel_2026-11-25.json"
    pinned.parent.mkdir()
    pinned.write_text('{"formula":"ribe_8_42"}\n', encoding="utf-8")
    page = tmp_path / "documents/eurostat/note.html"
    page.parent.mkdir(parents=True)
    page.write_text(
        """
        <html lang="en-GB">
        <meta property="og:title" content="Euro indicators note">
        <meta property="article:published_time" content="2026-11-18T10:00:00Z">
        <link href="https://example.test/euro-indicators/note" rel="canonical">
        Euro indicators
        Geographical information
        EA20 until December 2025
        """,
        encoding="utf-8",
    )
    import asset_ia.product.hicp_pilot as pilot

    original = pilot.DIFFERENTIAL
    pins = pilot.RELEASE_PINS
    snapshots = pilot.SNAPSHOT_PINS
    documents = pilot.DOCUMENT_PINS
    pilot.DIFFERENTIAL = {
        "path": DIFFERENTIAL["path"],
        "hash": hashlib.sha256(pinned.read_bytes()).hexdigest(),
    }
    pilot.SNAPSHOT_PINS = ()
    pilot.DOCUMENT_PINS = ()
    pilot.RELEASE_PINS = (
        {
            "path": "documents/eurostat/note.html",
            "hash": hashlib.sha256(page.read_bytes()).hexdigest(),
            "excerpts": (("EA20 until December 2025", "Geographical information"),),
            "targets": ((("ck.inflation.hicp_euro_area", "contexte"),),),
        },
    )
    governance = Governance(Clock(datetime(2026, 11, 25, 9, 0, tzinfo=timezone.utc)))
    try:
        status = build_pilot_candidates(governance, corpus_root=tmp_path)
        assert status["passages_linked"] == 1
        assert status["fiches_validated"] == []
        assert status["knowledge"].items["ck.inflation.hicp_euro_area"]["status"] == "under_review"
        assert all(row["evidence"] == [] for row in status["theme_only"])
        pilot.RELEASE_PINS = (
            {
                "path": "documents/eurostat/note.html",
                "hash": "0" * 64,
                "excerpts": (("EA20 until December 2025", "Geographical information"),),
                "targets": ((("ck.inflation.hicp_euro_area", "contexte"),),),
            },
        )
        with pytest.raises(AssetError) as error:
            build_pilot_candidates(
                Governance(Clock(datetime(2026, 11, 25, 9, 0, tzinfo=timezone.utc))),
                corpus_root=tmp_path,
            )
        assert error.value.code == PRECONDITION_FAILED
    finally:
        pilot.DIFFERENTIAL = original
        pilot.RELEASE_PINS = pins
        pilot.SNAPSHOT_PINS = snapshots
        pilot.DOCUMENT_PINS = documents


def test_deposited_snapshots_are_restored_and_a_bad_file_hash_is_refused(tmp_path: Path):
    pinned = tmp_path / "sd" / "controle_differentiel_2026-11-25.json"
    pinned.parent.mkdir()
    pinned.write_text('{"formula":"ribe_8_42"}\n', encoding="utf-8")
    maker = Governance(Clock(datetime(2026, 11, 25, 9, 0, tzinfo=timezone.utc)))
    register_institutional_sources(maker)
    record = SourceData(maker).ingest(
        actor="source_data",
        source_id="eurostat",
        series_ref="prc_hicp_ctr/M/PC_PNT/NRG/EA",
        unit="PC_PNT",
        frequency="M",
        as_of="2026-11-25T08:00:53Z",
        observations=[{"period": "2026-09-01", "value": "1.72"}],
    )
    snapshot_path = tmp_path / "sd" / "ingest.json"
    snapshot_path.write_text("[" + __import__("json").dumps(record) + "]\n", encoding="utf-8")
    import asset_ia.product.hicp_pilot as pilot

    original = pilot.DIFFERENTIAL
    pins = pilot.RELEASE_PINS
    snapshots = pilot.SNAPSHOT_PINS
    documents = pilot.DOCUMENT_PINS
    pilot.DIFFERENTIAL = {
        "path": DIFFERENTIAL["path"],
        "hash": hashlib.sha256(pinned.read_bytes()).hexdigest(),
    }
    pilot.RELEASE_PINS = ()
    pilot.DOCUMENT_PINS = ()
    pilot.SNAPSHOT_PINS = (
        {
            "path": "sd/ingest.json",
            "hash": hashlib.sha256(snapshot_path.read_bytes()).hexdigest(),
            "count": 1,
        },
    )
    try:
        status = build_pilot_candidates(
            Governance(Clock(datetime(2026, 11, 25, 9, 0, tzinfo=timezone.utc))),
            corpus_root=tmp_path,
        )
        assert status["snapshots_linked"] == 1
        assert status["fiches_validated"] == []
        item = status["knowledge"].items["ck.inflation.contribution_to_hicp"]
        assert item["status"] == "under_review"
        pilot.SNAPSHOT_PINS = ({"path": "sd/ingest.json", "hash": "0" * 64, "count": 1},)
        pilot.DOCUMENT_PINS = ()
        with pytest.raises(AssetError) as error:
            build_pilot_candidates(
                Governance(Clock(datetime(2026, 11, 25, 9, 0, tzinfo=timezone.utc))),
                corpus_root=tmp_path,
            )
        assert error.value.code == PRECONDITION_FAILED
    finally:
        pilot.DIFFERENTIAL = original
        pilot.RELEASE_PINS = pins
        pilot.SNAPSHOT_PINS = snapshots
        pilot.DOCUMENT_PINS = documents


def test_the_manual_and_glossary_are_relinked_without_storing_ecb_text(tmp_path: Path):
    pinned = tmp_path / "sd" / "controle_differentiel_2026-11-25.json"
    pinned.parent.mkdir()
    pinned.write_text('{"formula":"ribe_8_42"}\n', encoding="utf-8")
    pdf_path = tmp_path / "documents/eurostat/manual.pdf"
    page_path = tmp_path / "documents/eurostat/page.html"
    glossary_path = tmp_path / "documents/ecb/glossary.html"
    pdf_path.parent.mkdir(parents=True)
    glossary_path.parent.mkdir(parents=True)
    pdf_path.write_bytes(render_pdf(ANNUAL_CONTRIBUTION_EXCERPT + " Section 8.6.3, page 279"))
    page_path.write_text(
        """
        <html lang="en-GB">
        <meta property="og:title" content="Harmonised Index of Consumer Prices (HICP) Methodological manual – 2024 edition">
        <meta property="og:book:release_date" content="2024-02-28T10:00:00Z">
        <meta property="og:book:author" content="Eurostat">
        <span>doi:</span> 10.2785/055028
        """,
        encoding="utf-8",
    )
    glossary_path.write_text(
        """
        <html lang="en">
        <meta property="article:published_time" content="2026-03-09">
        <meta property="og:title" content="ECB glossary">
        <meta name="author" content="European Central Bank">
        <link rel="canonical" href="https://www.ecb.europa.eu/services/glossary/html/act4h.en.html">
        """,
        encoding="utf-8",
    )
    import asset_ia.product.hicp_pilot as pilot

    original = pilot.DIFFERENTIAL
    pins = pilot.RELEASE_PINS
    snapshots = pilot.SNAPSHOT_PINS
    documents = pilot.DOCUMENT_PINS
    pilot.DIFFERENTIAL = {
        "path": DIFFERENTIAL["path"],
        "hash": hashlib.sha256(pinned.read_bytes()).hexdigest(),
    }
    pilot.RELEASE_PINS = ()
    pilot.SNAPSHOT_PINS = ()
    pilot.DOCUMENT_PINS = (
        {
            "pdf": "documents/eurostat/manual.pdf",
            "pdf_hash": hashlib.sha256(pdf_path.read_bytes()).hexdigest(),
            "page": "documents/eurostat/page.html",
            "page_hash": hashlib.sha256(page_path.read_bytes()).hexdigest(),
            "glossary": "documents/ecb/glossary.html",
            "glossary_hash": hashlib.sha256(glossary_path.read_bytes()).hexdigest(),
        },
    )
    try:
        status = build_pilot_candidates(
            Governance(Clock(datetime(2026, 11, 25, 9, 0, tzinfo=timezone.utc))),
            corpus_root=tmp_path,
        )
        assert status["documents_linked"] == 3
        assert status["fiches_validated"] == []
        knowledge = status["knowledge"]
        assert knowledge.items["ck.inflation.hicp_euro_area"]["status"] == "under_review"
        glossary = next(row for row in knowledge.evidence.values() if row["role"] == "soutient")
        assert knowledge.library.documents[glossary["target_id"]]["text_stored"] is False
    finally:
        pilot.DIFFERENTIAL = original
        pilot.RELEASE_PINS = pins
        pilot.SNAPSHOT_PINS = snapshots
        pilot.DOCUMENT_PINS = documents


def test_the_pinned_reference_case_is_rerun_and_a_failure_blocks_the_pilot(tmp_path, monkeypatch):
    pinned = tmp_path / "sd" / "controle_differentiel_2026-11-25.json"
    pinned.parent.mkdir()
    pinned.write_text('{"formula":"ribe_8_42"}\n', encoding="utf-8")
    import asset_ia.product.hicp_pilot as pilot

    original = pilot.DIFFERENTIAL
    pins = pilot.RELEASE_PINS
    snapshots = pilot.SNAPSHOT_PINS
    documents = pilot.DOCUMENT_PINS
    pilot.DIFFERENTIAL = {
        "path": DIFFERENTIAL["path"],
        "hash": hashlib.sha256(pinned.read_bytes()).hexdigest(),
    }
    pilot.RELEASE_PINS = ()
    pilot.SNAPSHOT_PINS = ()
    pilot.DOCUMENT_PINS = ()
    try:
        status = build_pilot_candidates(
            Governance(Clock(datetime(2026, 11, 25, 9, 0, tzinfo=timezone.utc))),
            corpus_root=tmp_path,
        )
        assert status["golden"] == {
            "method_id": "f14.hicp.annual_contribution",
            "passed": True,
            "cases": 1,
        }
        assert "result" not in status["golden"]
        assert status["fiches_validated"] == []
        monkeypatch.setattr(
            pilot,
            "run_declared",
            lambda *_args, **_kwargs: [{"passed": False}],
        )
        with pytest.raises(AssetError) as error:
            build_pilot_candidates(
                Governance(Clock(datetime(2026, 11, 25, 9, 0, tzinfo=timezone.utc))),
                corpus_root=tmp_path,
            )
        assert error.value.code == PRECONDITION_FAILED
    finally:
        pilot.DIFFERENTIAL = original
        pilot.RELEASE_PINS = pins
        pilot.SNAPSHOT_PINS = snapshots
        pilot.DOCUMENT_PINS = documents


def test_a_theme_only_rule_refuses_a_deposited_passage(tmp_path: Path):
    pinned = tmp_path / "sd" / "controle_differentiel_2026-11-25.json"
    pinned.parent.mkdir()
    pinned.write_text('{"formula":"ribe_8_42"}\n', encoding="utf-8")
    page = tmp_path / "documents/eurostat/note.html"
    page.parent.mkdir(parents=True)
    page.write_text(
        """
        <html lang="en-GB">
        <meta property="og:title" content="Euro indicators note">
        <meta property="article:published_time" content="2026-11-18T10:00:00Z">
        <link href="https://example.test/euro-indicators/note" rel="canonical">
        Euro indicators
        Descriptive register
        No causality is stated.
        """,
        encoding="utf-8",
    )
    import asset_ia.product.hicp_pilot as pilot

    original = pilot.DIFFERENTIAL
    pins = pilot.RELEASE_PINS
    snapshots = pilot.SNAPSHOT_PINS
    documents = pilot.DOCUMENT_PINS
    pilot.DIFFERENTIAL = {
        "path": DIFFERENTIAL["path"],
        "hash": hashlib.sha256(pinned.read_bytes()).hexdigest(),
    }
    pilot.SNAPSHOT_PINS = ()
    pilot.DOCUMENT_PINS = ()
    pilot.RELEASE_PINS = (
        {
            "path": "documents/eurostat/note.html",
            "hash": hashlib.sha256(page.read_bytes()).hexdigest(),
            "excerpts": (("No causality is stated.", "Descriptive register"),),
            "targets": ((("ck.inflation.no_causality", "contexte"),),),
        },
    )
    try:
        with pytest.raises(AssetError) as error:
            build_pilot_candidates(
                Governance(Clock(datetime(2026, 11, 25, 9, 0, tzinfo=timezone.utc))),
                corpus_root=tmp_path,
            )
        assert error.value.code == PRECONDITION_FAILED
    finally:
        pilot.DIFFERENTIAL = original
        pilot.RELEASE_PINS = pins
        pilot.SNAPSHOT_PINS = snapshots
        pilot.DOCUMENT_PINS = documents


def test_a_dated_eurostat_page_supports_a_rule_without_validating_it(tmp_path: Path):
    pinned = tmp_path / "sd" / "controle_differentiel_2026-11-25.json"
    pinned.parent.mkdir()
    pinned.write_text('{"formula":"ribe_8_42"}\n', encoding="utf-8")
    page = tmp_path / "documents/eurostat/note.html"
    page.parent.mkdir(parents=True)
    page.write_text(
        """
        <html lang="en-GB">
        <meta property="og:title" content="Euro indicators note">
        <meta property="article:published_time" content="2026-10-16T10:00:00Z">
        <link href="https://example.test/euro-indicators/note" rel="canonical">
        Euro indicators
        Revisions and timetable
        The October flash is scheduled.
        """,
        encoding="utf-8",
    )
    import asset_ia.product.hicp_pilot as pilot

    original = pilot.DIFFERENTIAL
    pins = pilot.RELEASE_PINS
    snapshots = pilot.SNAPSHOT_PINS
    documents = pilot.DOCUMENT_PINS
    pilot.DIFFERENTIAL = {
        "path": DIFFERENTIAL["path"],
        "hash": hashlib.sha256(pinned.read_bytes()).hexdigest(),
    }
    pilot.SNAPSHOT_PINS = ()
    pilot.DOCUMENT_PINS = ()
    pilot.RELEASE_PINS = (
        {
            "path": "documents/eurostat/note.html",
            "hash": hashlib.sha256(page.read_bytes()).hexdigest(),
            "excerpts": (("The October flash is scheduled.", "Revisions and timetable"),),
            "targets": ((("ck.inflation.cutoff_september_2026", "contexte"),),),
        },
    )
    try:
        status = build_pilot_candidates(
            Governance(Clock(datetime(2026, 11, 25, 9, 0, tzinfo=timezone.utc))),
            corpus_root=tmp_path,
        )
        assert status["dated_documents_linked"] == 1
        assert status["fiches_validated"] == []
        item = status["knowledge"].items["ck.inflation.cutoff_september_2026"]
        assert item["status"] == "under_review"
        assert item["reviewer"] != item["proposer"]
        roles = {
            row["role"]
            for row in status["knowledge"].evidence.values()
            if row["item_id"] == "ck.inflation.cutoff_september_2026"
        }
        assert roles == {"contexte", "soutient"}
        coverage = {row["canonical_key"]: row for row in status["coverage"]}
        assert coverage["ck.inflation.cutoff_september_2026"]["kc06_ready"] is True
        assert coverage["ck.inflation.no_causality"]["kc06_ready"] is False
    finally:
        pilot.DIFFERENTIAL = original
        pilot.RELEASE_PINS = pins
        pilot.SNAPSHOT_PINS = snapshots
        pilot.DOCUMENT_PINS = documents


def test_an_unvalidated_rule_cannot_be_wired_into_the_calculation(tmp_path: Path):
    pinned = tmp_path / "sd" / "controle_differentiel_2026-11-25.json"
    pinned.parent.mkdir()
    pinned.write_text('{"formula":"ribe_8_42"}\n', encoding="utf-8")
    import asset_ia.product.hicp_pilot as pilot

    original = pilot.DIFFERENTIAL
    pins = pilot.RELEASE_PINS
    snapshots = pilot.SNAPSHOT_PINS
    documents = pilot.DOCUMENT_PINS
    pilot.DIFFERENTIAL = {
        "path": DIFFERENTIAL["path"],
        "hash": hashlib.sha256(pinned.read_bytes()).hexdigest(),
    }
    pilot.RELEASE_PINS = ()
    pilot.SNAPSHOT_PINS = ()
    pilot.DOCUMENT_PINS = ()
    governance = Governance(Clock(datetime(2026, 11, 25, 9, 0, tzinfo=timezone.utc)))
    registry = default_registry()
    previous = registry.get("f14.hicp.annual_contribution").implementation_status
    try:
        status = build_pilot_candidates(governance, corpus_root=tmp_path)
        knowledge = status["knowledge"]
        knowledge.decide_review(
            "ck.inflation.contribution_to_hicp",
            actor="validation",
            decision="complements",
            checklist={key: False for key in CHECKLIST_KEYS},
            packet_hash=packet_digest(
                review_packet(knowledge, "ck.inflation.contribution_to_hicp", actor="validation")
            ),
        )
        knowledge.add_relation(
            actor="investigation",
            from_item="ck.inflation.contribution_to_hicp",
            to_item="ck.inflation.cutoff_september_2026",
            relation="depends_on",
        )
        knowledge.submit_review(
            "ck.inflation.contribution_to_hicp",
            actor="investigation",
            reviewer="validation",
        )
        with pytest.raises(AssetError) as error:
            pilot.rerun_while_in_review(governance, status["knowledge"])
        assert error.value.code == PRECONDITION_FAILED
        assert status["fiches_validated"] == []
    finally:
        registry.mark_implementation("f14.hicp.annual_contribution", previous)
        pilot.DIFFERENTIAL = original
        pilot.RELEASE_PINS = pins
        pilot.SNAPSHOT_PINS = snapshots
        pilot.DOCUMENT_PINS = documents


def test_pilot_review_decision_payload_cites_the_displayed_packet(tmp_path: Path, monkeypatch):
    pinned = tmp_path / "sd" / "controle_differentiel_2026-11-25.json"
    pinned.parent.mkdir()
    pinned.write_text('{"formula":"ribe_8_42"}\n', encoding="utf-8")
    import asset_ia.product.hicp_pilot as pilot

    original = pilot.DIFFERENTIAL
    pins = pilot.RELEASE_PINS
    snapshots = pilot.SNAPSHOT_PINS
    documents = pilot.DOCUMENT_PINS
    pilot.DIFFERENTIAL = {
        "path": DIFFERENTIAL["path"],
        "hash": hashlib.sha256(pinned.read_bytes()).hexdigest(),
    }
    pilot.RELEASE_PINS = ()
    pilot.SNAPSHOT_PINS = ()
    pilot.DOCUMENT_PINS = ()
    governance = Governance(Clock(datetime(2026, 11, 25, 9, 0, tzinfo=timezone.utc)))
    try:
        status = build_pilot_candidates(governance, corpus_root=tmp_path)
        monkeypatch.setattr(pilot, "SCREEN_DIGESTS", dict(status["review_digests"]))
        key = "ck.inflation.contribution_to_hicp"
        payload = pilot_review_decision_payload(
            status["knowledge"],
            key,
            decision="rejeter",
            checklist={name: False for name in CHECKLIST_KEYS},
        )
        from asset_ia.contracts import validate

        validate("knowledge_review_decision.v1.json", payload)
        assert payload["packet_hash"] == status["review_digests"][key]
        index = pilot_review_index(status["knowledge"])
        assert index
        assert all(row["aligned_with_screen"] for row in index)
        message = pilot_review_decision_message(
            status["knowledge"],
            task_id="task-202611250902",
            canonical_key=key,
            decision="rejeter",
            checklist={name: False for name in CHECKLIST_KEYS},
        )
        assert message["message_type"] == "knowledge.review.decision"
        assert message["sender"] == "validation"
        assert message["payload"]["packet_hash"] == payload["packet_hash"]
        assert status["knowledge"].items[key]["status"] == "under_review"
    finally:
        pilot.DIFFERENTIAL = original
        pilot.RELEASE_PINS = pins
        pilot.SNAPSHOT_PINS = snapshots
        pilot.DOCUMENT_PINS = documents


def test_pilot_review_decision_message_dispatch_rejeter_changes_status(tmp_path: Path, monkeypatch):
    from asset_ia.akb.knowledge.interface import dispatch
    from asset_ia.ids import new_object_id
    from asset_ia.messages import build_message
    from asset_ia.clock import iso_utc

    pinned = tmp_path / "sd" / "controle_differentiel_2026-11-25.json"
    pinned.parent.mkdir()
    pinned.write_text('{"formula":"ribe_8_42"}\n', encoding="utf-8")
    import asset_ia.product.hicp_pilot as pilot

    original = pilot.DIFFERENTIAL
    pins = pilot.RELEASE_PINS
    snapshots = pilot.SNAPSHOT_PINS
    documents = pilot.DOCUMENT_PINS
    pilot.DIFFERENTIAL = {
        "path": DIFFERENTIAL["path"],
        "hash": hashlib.sha256(pinned.read_bytes()).hexdigest(),
    }
    pilot.RELEASE_PINS = ()
    pilot.SNAPSHOT_PINS = ()
    pilot.DOCUMENT_PINS = ()
    governance = Governance(Clock(datetime(2026, 11, 25, 9, 0, tzinfo=timezone.utc)))
    try:
        status = build_pilot_candidates(governance, corpus_root=tmp_path)
        monkeypatch.setattr(pilot, "SCREEN_DIGESTS", dict(status["review_digests"]))
        knowledge = status["knowledge"]
        key = "ck.inflation.contribution_to_hicp"
        message = pilot_review_decision_message(
            knowledge,
            task_id="task-202611250904",
            canonical_key=key,
            decision="rejeter",
            checklist={name: False for name in CHECKLIST_KEYS},
        )
        now = governance.clock.now()
        reply = dispatch(
            knowledge,
            build_message(
                message_type=message["message_type"],
                message_id=new_object_id("msg-", now=now),
                task_id=message["task_id"],
                sent_at=iso_utc(now),
                sender=message["sender"],
                payload=message["payload"],
            ),
        )
        assert reply["payload"]["accepted"] is True
        assert knowledge.items[key]["status"] == "rejected"
        index = {row["canonical_key"]: row for row in pilot_review_index(knowledge)}
        assert key not in index
        assert knowledge.items[key]["status"] == "rejected"
    finally:
        pilot.DIFFERENTIAL = original
        pilot.RELEASE_PINS = pins
        pilot.SNAPSHOT_PINS = snapshots
        pilot.DOCUMENT_PINS = documents


def test_pilot_surveillance_keeps_screen_digests_and_skips_expiry(tmp_path: Path, monkeypatch):
    pinned = tmp_path / "sd" / "controle_differentiel_2026-11-25.json"
    pinned.parent.mkdir()
    pinned.write_text('{"formula":"ribe_8_42"}\n', encoding="utf-8")
    import asset_ia.product.hicp_pilot as pilot

    original = pilot.DIFFERENTIAL
    pins = pilot.RELEASE_PINS
    snapshots = pilot.SNAPSHOT_PINS
    documents = pilot.DOCUMENT_PINS
    pilot.DIFFERENTIAL = {
        "path": DIFFERENTIAL["path"],
        "hash": hashlib.sha256(pinned.read_bytes()).hexdigest(),
    }
    pilot.RELEASE_PINS = ()
    pilot.SNAPSHOT_PINS = ()
    pilot.DOCUMENT_PINS = ()
    governance = Governance(Clock(datetime(2026, 11, 25, 9, 0, tzinfo=timezone.utc)))
    try:
        status = build_pilot_candidates(governance, corpus_root=tmp_path)
        monkeypatch.setattr(pilot, "SCREEN_DIGESTS", dict(status["review_digests"]))
        before = pilot.current_review_digests(status["knowledge"])
        surv = run_pilot_surveillance(status["knowledge"])
        assert surv["review_digests"] == before
        assert surv["beat"]["details"]["task"] == "knowledge_revalidation"
    finally:
        pilot.DIFFERENTIAL = original
        pilot.RELEASE_PINS = pins
        pilot.SNAPSHOT_PINS = snapshots
        pilot.DOCUMENT_PINS = documents


def test_pilot_surveillance_tick_via_orchestrator_keeps_screen_digests(tmp_path: Path, monkeypatch):
    pinned = tmp_path / "sd" / "controle_differentiel_2026-11-25.json"
    pinned.parent.mkdir()
    pinned.write_text('{"formula":"ribe_8_42"}\n', encoding="utf-8")
    import asset_ia.product.hicp_pilot as pilot

    original = pilot.DIFFERENTIAL
    pins = pilot.RELEASE_PINS
    snapshots = pilot.SNAPSHOT_PINS
    documents = pilot.DOCUMENT_PINS
    pilot.DIFFERENTIAL = {
        "path": DIFFERENTIAL["path"],
        "hash": hashlib.sha256(pinned.read_bytes()).hexdigest(),
    }
    pilot.RELEASE_PINS = ()
    pilot.SNAPSHOT_PINS = ()
    pilot.DOCUMENT_PINS = ()
    governance = Governance(Clock(datetime(2026, 11, 25, 9, 0, tzinfo=timezone.utc)))
    try:
        status = build_pilot_candidates(governance, corpus_root=tmp_path)
        monkeypatch.setattr(pilot, "SCREEN_DIGESTS", dict(status["review_digests"]))
        before = pilot.current_review_digests(status["knowledge"])
        tick = run_pilot_surveillance_tick(
            status["knowledge"],
            task_id="task-202611250901",
        )
        assert tick["review_digests"] == before
        assert tick["knowledge_metrics"]["revalidation_open"] == status["knowledge_metrics"]["revalidation_open"]
        assert any(
            event["action"] == "knowledge.metrics.snapshot"
            for event in governance.journal.events
        )
    finally:
        pilot.DIFFERENTIAL = original
        pilot.RELEASE_PINS = pins
        pilot.SNAPSHOT_PINS = snapshots
        pilot.DOCUMENT_PINS = documents


def test_a_changed_screen_digest_is_refused(tmp_path, monkeypatch):
    import asset_ia.product.hicp_pilot as pilot

    digest = "ab" * 32
    monkeypatch.setattr(pilot, "SCREEN_DIGESTS", {"ck.example": digest})
    monkeypatch.setattr(pilot, "SCREEN_PATH", "notes/screen.html")
    page = tmp_path / "notes/screen.html"
    page.parent.mkdir()
    page.write_text(('type="checkbox">' * 56) + digest, encoding="utf-8")
    pilot.verify_deposited_screen(tmp_path, {"ck.example": digest})
    with pytest.raises(AssetError) as error:
        pilot.verify_deposited_screen(tmp_path, {"ck.example": "0" * 64})
    assert error.value.code == PRECONDITION_FAILED


def test_revising_the_definition_requeues_the_method_only(tmp_path: Path):
    pinned = tmp_path / "sd" / "controle_differentiel_2026-11-25.json"
    pinned.parent.mkdir()
    pinned.write_text('{"formula":"ribe_8_42"}\n', encoding="utf-8")
    import asset_ia.product.hicp_pilot as pilot

    original = pilot.DIFFERENTIAL
    pins = pilot.RELEASE_PINS
    snapshots = pilot.SNAPSHOT_PINS
    documents = pilot.DOCUMENT_PINS
    pilot.DIFFERENTIAL = {
        "path": DIFFERENTIAL["path"],
        "hash": hashlib.sha256(pinned.read_bytes()).hexdigest(),
    }
    pilot.RELEASE_PINS = ()
    pilot.SNAPSHOT_PINS = ()
    pilot.DOCUMENT_PINS = ()
    try:
        status = build_pilot_candidates(
            Governance(Clock(datetime(2026, 11, 25, 9, 0, tzinfo=timezone.utc))),
            corpus_root=tmp_path,
        )
        knowledge = status["knowledge"]
        definition = knowledge.items["ck.inflation.hicp_euro_area"]
        previous = definition["current_version_id"]
        statement = knowledge.versions[previous]["statement"]
        before = packet_digest(
            review_packet(knowledge, "ck.inflation.contribution_to_hicp", actor="validation")
        )
        knowledge.revise_item(
            "ck.inflation.hicp_euro_area",
            actor="investigation",
            statement=statement + " Formulation révisée.",
            change_reason="Précision de formulation.",
        )
        current = knowledge.items["ck.inflation.hicp_euro_area"]["current_version_id"]
        assert previous != current
        after = packet_digest(
            review_packet(knowledge, "ck.inflation.contribution_to_hicp", actor="validation")
        )
        assert after != before
        try:
            decide_matching_packet(
                knowledge,
                "ck.inflation.contribution_to_hicp",
                actor="validation",
                decision="complements",
                checklist={key: False for key in CHECKLIST_KEYS},
                packet_hash=before,
            )
        except AssetError as error:
            assert error.code == PRECONDITION_FAILED
            assert "périmé" in error.cause
        else:
            raise AssertionError("empreinte d'avant la révision acceptée")
        assert knowledge.versions[current]["impact"] == ["ck.inflation.contribution_to_hicp"]
        assert not any(row["version_id"] == current for row in knowledge.evidence.values())
        assert knowledge.items["ck.inflation.hicp_euro_area"]["status"] == "under_review"
        assert knowledge.items["ck.inflation.contribution_to_hicp"]["status"] == "under_review"
        assert knowledge.items["ck.inflation.no_causality"]["status"] == "candidate"
        assert any(
            row["item_id"] == "ck.inflation.contribution_to_hicp"
            and row["trigger"] == "dependency_changed"
            for row in knowledge.queue.values()
        )
        assert not any(
            row["item_id"] == "ck.inflation.no_causality" for row in knowledge.queue.values()
        )
        try:
            knowledge.decide_review(
                "ck.inflation.contribution_to_hicp",
                actor="validation",
                decision="valider",
                checklist={key: True for key in CHECKLIST_KEYS},
            )
        except AssetError as error:
            assert error.code == PRECONDITION_FAILED
            assert "dépendance" in error.cause
        else:
            raise AssertionError("méthode IPCH validée malgré la définition en revue")
        order = [row["canonical_key"] for row in review_queue(knowledge, actor="validation")]
        assert order.index("ck.inflation.hicp_euro_area") < order.index(
            "ck.inflation.contribution_to_hicp"
        )
        assert not any(item["status"] == "validated" for item in knowledge.items.values())
    finally:
        pilot.DIFFERENTIAL = original
        pilot.RELEASE_PINS = pins
        pilot.SNAPSHOT_PINS = snapshots
        pilot.DOCUMENT_PINS = documents
