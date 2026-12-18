"""Parcours pilote IPCH — triangulation revue (preflight, index, collect, orchestrateur)."""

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
from asset_ia.contracts import validate
from asset_ia.product.pilot_e15_human_actions import human_actions_from_e15
from asset_ia.product.pilot_e15_next_action import next_human_action_from_e15
from asset_ia.product.pilot_e15_progress import e15_progress_from_status
from asset_ia.product.pilot_e15_status import e15_status_from_public
from asset_ia.product.pilot_hicp_checks_bundle import parse_pilot_hicp_checks_stdout
from asset_ia.product.pilot_preflight import (
    preflight_public,
    review_index_payload,
    revue_shared_from_public,
)

REPO_ROOT = Path(__file__).resolve().parents[2]
CHECKS = REPO_ROOT / "scripts" / "pilot_hicp_checks.sh"
REVIEW_KEYS = (
    "publishable",
    "in_review",
    "review_packets",
    "review_journal",
    "review_journal_hints",
)


def _corpus_root() -> Path:
    raw = os.environ.get("ASSET_IA_CORPUS_ROOT", "/Users/gab/Documents/asset-ia-corpus")
    return Path(raw)


@pytest.fixture()
def deposited_corpus():
    root = _corpus_root()
    if not (root / SCREEN_PATH).is_file():
        pytest.skip("corpus IPCH déposé absent (ASSET_IA_CORPUS_ROOT)")
    return root


def _subprocess_json(script: str, corpus: Path) -> dict:
    env = os.environ.copy()
    env["PYTHONPATH"] = str(REPO_ROOT / "src")
    env["ASSET_IA_CORPUS_ROOT"] = str(corpus)
    result = subprocess.run(
        [sys.executable, str(REPO_ROOT / "scripts" / script)],
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 0, result.stderr
    return json.loads(result.stdout)


def _checks_blocks(corpus: Path) -> dict:
    env = os.environ.copy()
    env["PYTHONPATH"] = str(REPO_ROOT / "src")
    env["ASSET_IA_CORPUS_ROOT"] = str(corpus)
    result = subprocess.run(
        ["bash", str(CHECKS)],
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 0, result.stderr
    return parse_pilot_hicp_checks_stdout(result.stdout)


def test_revue_surfaces_match_on_deposited_corpus(deposited_corpus):
    public = preflight_public(deposited_corpus)
    shared = revue_shared_from_public(public)
    expected_e15 = e15_status_from_public(public)
    expected_human = human_actions_from_e15(expected_e15)
    expected_next = next_human_action_from_e15(expected_e15)
    expected_progress = e15_progress_from_status(expected_e15)
    validate("pilot_e15_status.v1.json", expected_e15)
    validate("pilot_e15_human_actions.v1.json", expected_human)
    index_block = review_index_payload(public)
    assert index_block["in_review"] == shared["in_review"]
    assert index_block["review_packets"] == shared["review_packets"]
    assert index_block["publishable"] == shared["publishable"]

    preflight_cli = _subprocess_json("pilot_review_preflight.py", deposited_corpus)
    for key in REVIEW_KEYS:
        assert preflight_cli[key] == shared[key]
    assert preflight_cli["dated_blocked"] == public["dated_blocked"]
    assert preflight_cli["screen_digests_aligned"] == public["screen_digests_aligned"]

    index_cli = _subprocess_json("pilot_review_index.py", deposited_corpus)
    assert index_cli == {
        "in_review": shared["in_review"],
        "review_packets": shared["review_packets"],
        "publishable": shared["publishable"],
        "dated_blocked": preflight_cli["dated_blocked"],
    }

    governance = pilot_governance()
    report = collect(
        AssetIA(library=ResearchLibrary(governance)),
        pilot_corpus_root=str(deposited_corpus),
    )
    know = next(row for row in report["domains"] if row["domain"] == "connaissance")
    pilot = know["pilot_hicp"]
    assert pilot["status"] == "ok"
    assert pilot["publishable"] == shared["publishable"]
    assert pilot["in_review_count"] == len(shared["in_review"])
    assert pilot["review_packets"] == shared["review_packets"]
    assert pilot["review_journal"] == shared["review_journal"]
    assert pilot["review_journal_hints"] == shared["review_journal_hints"]
    validate("pilot_e15_status.v1.json", pilot["e15_status"])
    assert pilot["e15_status"] == expected_e15
    validate("pilot_e15_human_actions.v1.json", pilot["human_actions"])
    assert pilot["human_actions"] == expected_human
    validate("pilot_e15_next_action.v1.json", pilot["next_action"])
    assert pilot["next_action"] == expected_next
    validate("pilot_e15_progress.v1.json", pilot["e15_progress"])
    assert pilot["e15_progress"] == expected_progress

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
    slice_ = {key: coverage[key] for key in REVIEW_KEYS}
    assert slice_ == shared
    assert coverage["e15_status"] == expected_e15
    validate("pilot_e15_human_actions.v1.json", coverage["human_actions"])
    assert coverage["human_actions"] == expected_human
    validate("pilot_e15_next_action.v1.json", coverage["next_action"])
    assert coverage["next_action"] == expected_next
    validate("pilot_e15_progress.v1.json", coverage["e15_progress"])
    assert coverage["e15_progress"] == expected_progress
    e15_cli = _subprocess_json("pilot_e15_status.py", deposited_corpus)
    assert e15_cli == expected_e15
    human_cli = _subprocess_json("pilot_e15_human_actions.py", deposited_corpus)
    assert human_cli == expected_human
    next_cli = _subprocess_json("pilot_e15_next_action.py", deposited_corpus)
    assert next_cli == expected_next
    progress_cli = _subprocess_json("pilot_e15_progress.py", deposited_corpus)
    assert progress_cli == expected_progress
    checks = _checks_blocks(deposited_corpus)
    assert checks["e15_status"] == expected_e15
    assert checks["human_actions"] == expected_human
    assert checks["e15_progress"] == expected_progress
    assert checks["next_action"] == expected_next