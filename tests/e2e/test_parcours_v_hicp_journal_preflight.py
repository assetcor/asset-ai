"""Parcours pilote IPCH — journal_status + schéma payload décision sur corpus déposé."""

from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

from asset_ia.contracts import validate
from asset_ia.product.hicp_pilot import SCREEN_PATH
from asset_ia.product.pilot_preflight import preflight_public, review_index

REPO_ROOT = Path(__file__).resolve().parents[2]
CHECKLIST_REJETER = REPO_ROOT / "tests/fixtures/pilot_checklist_rejeter.json"


def _corpus_root() -> Path:
    raw = os.environ.get("ASSET_IA_CORPUS_ROOT", "/Users/gab/Documents/asset-ia-corpus")
    return Path(raw)


@pytest.fixture()
def deposited_corpus():
    root = _corpus_root()
    if not (root / SCREEN_PATH).is_file():
        pytest.skip("corpus IPCH déposé absent (ASSET_IA_CORPUS_ROOT)")
    return root


def test_journal_status_cli_matches_preflight_review_journal(deposited_corpus):
    public = preflight_public(deposited_corpus)
    env = os.environ.copy()
    env["PYTHONPATH"] = str(REPO_ROOT / "src")
    env["ASSET_IA_CORPUS_ROOT"] = str(deposited_corpus)
    result = subprocess.run(
        [sys.executable, str(REPO_ROOT / "scripts" / "pilot_review_journal_status.py")],
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 0, result.stderr
    cli = json.loads(result.stdout)
    validate("pilot_review_journal_summary.v1.json", cli)
    assert cli == public["review_journal"]


def test_decision_cli_payload_matches_review_decision_contract(deposited_corpus):
    index = review_index(deposited_corpus)
    if not index["in_review"]:
        pytest.skip("file under_review vide (post-E-15)")
    item_id = index["in_review"][0]
    row = next(packet for packet in index["review_packets"] if packet["canonical_key"] == item_id)
    env = os.environ.copy()
    env["PYTHONPATH"] = str(REPO_ROOT / "src")
    env["ASSET_IA_CORPUS_ROOT"] = str(deposited_corpus)
    result = subprocess.run(
        [
            sys.executable,
            str(REPO_ROOT / "scripts" / "pilot_review_decision.py"),
            "--item-id",
            item_id,
            "--decision",
            "rejeter",
            "--task-id",
            "task-202612071200",
            "--checklist",
            str(CHECKLIST_REJETER),
        ],
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 0, result.stderr
    message = json.loads(result.stdout)
    validate("knowledge_review_decision.v1.json", message["payload"])
    assert message["payload"]["packet_hash"] == row["packet_hash"]