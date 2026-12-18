"""Partie 7.6 — indicateurs de suivi. Aucun chiffre inventé."""

import hashlib
from datetime import datetime, timezone
from pathlib import Path

from asset_ia.clock import Clock
from asset_ia.contracts import load_json, validate
from asset_ia.akb.library.store import ResearchLibrary
from asset_ia.governance import Governance
from asset_ia.loop import AssetIA
from asset_ia.ops.indicators import collect
from asset_ia.product.hicp_import import DIFFERENTIAL


START = datetime(2026, 11, 18, 10, 0, tzinfo=timezone.utc)
DOMAINS = (
    "tracabilite",
    "integrite",
    "recherche",
    "connaissance",
    "prevision",
    "exploitation",
    "cout",
)


def test_catalog_lists_seven_domains_with_targets():
    catalog = load_json("indicators_7_6.v1.json")
    assert [row["domain"] for row in catalog["domains"]] == list(DOMAINS)
    for row in catalog["domains"]:
        assert row["target"]
        assert row["indicator"]


def test_collect_does_not_invent_recall_or_occupancy():
    system = AssetIA(Clock(START))
    report = collect(system)
    assert [row["domain"] for row in report["domains"]] == list(DOMAINS)
    by_id = {row["domain"]: row for row in report["domains"]}
    assert by_id["recherche"]["status"] == "INSUFFICIENT_DATA"
    assert by_id["exploitation"]["occupancy"]["status"] == "INSUFFICIENT_DATA"
    assert by_id["exploitation"]["index_lag"]["status"] == "INSUFFICIENT_DATA"
    assert by_id["prevision"]["status"] == "INSUFFICIENT_DATA"
    assert by_id["integrite"]["chain_ok"] == "1"
    assert "0.25" not in str(report)


def test_collect_omits_pilot_hicp_without_corpus_root():
    system = AssetIA(Clock(START))
    report = collect(system)
    know = next(row for row in report["domains"] if row["domain"] == "connaissance")
    assert "pilot_hicp" not in know


def test_collect_includes_pilot_hicp_when_corpus_root_is_given(tmp_path: Path):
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
    pilot_clock = Clock(datetime(2026, 11, 25, 9, 0, tzinfo=timezone.utc))
    governance = Governance(pilot_clock)
    system = AssetIA(library=ResearchLibrary(governance))
    try:
        report = collect(system, pilot_corpus_root=str(tmp_path))
        know = next(row for row in report["domains"] if row["domain"] == "connaissance")
        block = know["pilot_hicp"]
        validate("pilot_hicp_indicators.v1.json", block)
        assert block["status"] == "ok"
        assert block["publishable"] is False
        assert block["in_review_count"] >= 1
        assert block["dated_fiche_blocked"] is True
        assert "screen_digests_aligned" in block
        assert block["review_packets"]
        assert block["review_packets"][0]["packet_hash"]
        assert block["review_journal"]["present"] is False
        assert block["review_journal"]["line_count"] == 0
    finally:
        pilot.DIFFERENTIAL = original
        pilot.RELEASE_PINS = pins
        pilot.SNAPSHOT_PINS = snapshots
        pilot.DOCUMENT_PINS = documents


def test_collect_reflects_journal_after_append(tmp_path: Path):
    pinned = tmp_path / "sd" / "controle_differentiel_2026-11-25.json"
    pinned.parent.mkdir()
    pinned.write_text('{"formula":"ribe_8_42"}\n', encoding="utf-8")
    import asset_ia.product.hicp_pilot as pilot
    from asset_ia.akb.knowledge.vocab import CHECKLIST_KEYS
    from asset_ia.product.hicp_pilot import build_pilot_candidates, pilot_review_decision_message
    from asset_ia.product.pilot_review_journal import append_journal_entry

    original = pilot.DIFFERENTIAL
    pins = pilot.RELEASE_PINS
    snapshots = pilot.SNAPSHOT_PINS
    documents = pilot.DOCUMENT_PINS
    screens = dict(pilot.SCREEN_DIGESTS)
    pilot.DIFFERENTIAL = {
        "path": DIFFERENTIAL["path"],
        "hash": hashlib.sha256(pinned.read_bytes()).hexdigest(),
    }
    pilot.RELEASE_PINS = ()
    pilot.SNAPSHOT_PINS = ()
    pilot.DOCUMENT_PINS = ()
    clock = Clock(datetime(2026, 11, 25, 9, 0, tzinfo=timezone.utc))
    root = str(tmp_path)
    try:
        before = collect(
            AssetIA(library=ResearchLibrary(Governance(clock))),
            pilot_corpus_root=root,
        )
        know = next(row for row in before["domains"] if row["domain"] == "connaissance")
        base = know["pilot_hicp"]["in_review_count"]
        pilot.SCREEN_DIGESTS = {}
        status = build_pilot_candidates(Governance(clock), corpus_root=tmp_path)
        key = "ck.inflation.contribution_to_hicp"
        message = pilot_review_decision_message(
            status["knowledge"],
            task_id="task-202611251201",
            canonical_key=key,
            decision="rejeter",
            checklist={name: False for name in CHECKLIST_KEYS},
            require_screen_digest=False,
        )
        append_journal_entry(tmp_path, message, recorded_at="2026-11-25T12:01:00Z")
        after = collect(
            AssetIA(library=ResearchLibrary(Governance(clock))),
            pilot_corpus_root=root,
        )
        know = next(row for row in after["domains"] if row["domain"] == "connaissance")
        block = know["pilot_hicp"]
        assert block["review_journal"]["line_count"] == 1
        assert block["in_review_count"] == base - 1
    finally:
        pilot.DIFFERENTIAL = original
        pilot.RELEASE_PINS = pins
        pilot.SNAPSHOT_PINS = snapshots
        pilot.DOCUMENT_PINS = documents
        pilot.SCREEN_DIGESTS = screens


def test_traceability_is_one_when_objects_have_provenance():
    system = AssetIA(Clock(START))
    system.governance.register_object(
        actor="source_adapter",
        object_id="doc-2026-000123",
        object_type="document",
        data_class="public",
        provenance={"author": "adaptateur"},
        version_label="1",
    )
    report = collect(system)
    share = next(row for row in report["domains"] if row["domain"] == "tracabilite")
    assert share["published_with_provenance"]["share"] == "1"
    assert share["status"] == "ok"
