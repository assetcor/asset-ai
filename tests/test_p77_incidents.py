"""Partie 7.7 — incidents. Critique : arrêt des écritures ; compte rendu obligatoire."""

from datetime import datetime, timezone

import pytest

from asset_ia.clock import Clock
from asset_ia.contracts import load_json
from asset_ia.errors import PRECONDITION_FAILED, AssetError
from asset_ia.governance.store import Governance
from asset_ia.governance.watch import Watch
from asset_ia.ops.incidents import classify, close_incident, open_incident


START = datetime(2026, 11, 18, 10, 0, tzinfo=timezone.utc)


def test_catalog_three_levels_and_critical_kinds():
    catalog = load_json("incidents_7_7.v1.json")
    assert [row["id"] for row in catalog["levels"]] == ["critique", "eleve", "moyen"]
    assert classify("journal_broken") == "critique"
    assert classify("missing_heartbeat") == "eleve"
    assert classify("api_limit") == "moyen"
    assert catalog["report_fields"] == ["cause", "effect", "correction", "prevention"]


def test_critical_incident_halts_journal_writes():
    gov = Governance(Clock(START))
    record = open_incident(
        gov,
        kind="journal_broken",
        cause="chaîne rompue",
        effect="journal non fiable",
    )
    assert record["level"] == "critique"
    assert gov.writes_halted is True
    with pytest.raises(AssetError) as caught:
        gov.journal.append(actor="orchestrator", action="probe")
    assert caught.value.code == PRECONDITION_FAILED


def test_critical_close_requires_correction_and_prevention():
    gov = Governance(Clock(START))
    record = open_incident(
        gov,
        kind="exposed_key",
        cause="clé dans un dump",
        effect="secret potentiel",
    )
    with pytest.raises(AssetError):
        close_incident(gov, record["incident_id"], actor="validation", correction="rotée")
    closed = close_incident(
        gov,
        record["incident_id"],
        actor="validation",
        correction="clé rotée, dump détruit",
        prevention="scan 7.2 à chaque modification",
    )
    assert closed["status"] == "clos"
    assert closed["prevention"]


def test_broken_chain_opens_critical_without_writing_the_journal():
    gov = Governance(Clock(START))
    watch = Watch(gov)
    gov.journal.append(actor="orchestrator", action="probe", details={"n": "1"})
    gov.journal._events[-1]["details"] = {"n": "2"}
    with pytest.raises(AssetError):
        watch.run_hash_chain_verify()
    assert gov.incidents[0]["kind"] == "journal_broken"
    assert not any(event["action"] == "alert.journal.broken" for event in gov.journal.events)
