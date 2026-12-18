"""Parcours pilote IPCH — preflight aligné sur orchestrateur et indicateurs."""

from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

from asset_ia.akb.library.store import ResearchLibrary
from asset_ia.ids import new_object_id
from asset_ia.loop import AssetIA
from asset_ia.messages import build_message
from asset_ia.ops.indicators import collect
from asset_ia.product.hicp_pilot import SCREEN_PATH, pilot_collected_at, pilot_governance
from asset_ia.product.pilot_preflight import preflight_public

REPO_ROOT = Path(__file__).resolve().parents[2]


def _corpus_root() -> Path:
    raw = os.environ.get("ASSET_IA_CORPUS_ROOT", "/Users/gab/Documents/asset-ia-corpus")
    return Path(raw)


@pytest.fixture()
def deposited_corpus():
    root = _corpus_root()
    if not (root / SCREEN_PATH).is_file():
        pytest.skip("corpus IPCH déposé absent (ASSET_IA_CORPUS_ROOT)")
    return root


def test_preflight_cli_matches_collect_and_orchestrator(deposited_corpus):
    governance = pilot_governance()
    report = collect(
        AssetIA(library=ResearchLibrary(governance)),
        pilot_corpus_root=str(deposited_corpus),
    )
    know = next(row for row in report["domains"] if row["domain"] == "connaissance")
    pilot = know["pilot_hicp"]
    assert pilot["status"] == "ok"
    orchestrator = AssetIA(library=ResearchLibrary(governance))
    now = governance.clock.now()
    collected = pilot_collected_at().strftime("%Y-%m-%dT%H:%M:%SZ")
    reply = orchestrator.handle(
        build_message(
            message_type="orchestrator.task.create",
            message_id=new_object_id("msg-", now=now),
            task_id=new_object_id("task-", now=now),
            sent_at=collected,
            sender="interface",
            payload={
                "mode": "automatique",
                "pilot_task": "hicp_surveillance",
                "corpus_root": str(deposited_corpus),
            },
        )
    )
    coverage = reply["payload"]["coverage"]
    env = os.environ.copy()
    env["PYTHONPATH"] = str(REPO_ROOT / "src")
    env["ASSET_IA_CORPUS_ROOT"] = str(deposited_corpus)
    result = subprocess.run(
        [sys.executable, str(REPO_ROOT / "scripts" / "pilot_review_preflight.py")],
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 0, result.stderr
    cli = json.loads(result.stdout)
    expected_cli = preflight_public(deposited_corpus)
    assert cli == expected_cli
    assert "knowledge_metrics" not in cli
    assert cli["in_review"] == coverage["in_review"]
    assert cli["review_packets"] == coverage["review_packets"]
    assert cli["review_journal"] == coverage["review_journal"]
    assert cli["review_journal"] == pilot["review_journal"]
    assert cli["publishable"] == pilot["publishable"]
    assert cli["screen_digests_aligned"] == pilot["screen_digests_aligned"]
    assert cli["review_journal_hints"] == coverage["review_journal_hints"]
    assert cli["review_journal_hints"] == pilot["review_journal_hints"]