"""Parcours pilote IPCH — dry-run append journal sur corpus déposé (sans écriture)."""

from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

import pytest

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


def test_journal_append_dry_run_leaves_deposited_journal_unchanged(deposited_corpus):
    before = preflight_public(deposited_corpus)
    index = review_index(deposited_corpus)
    if not index["in_review"]:
        pytest.skip("file under_review vide (post-E-15)")
    item_id = index["in_review"][0]
    task_id = "task-202612071100"
    env = os.environ.copy()
    env["PYTHONPATH"] = str(REPO_ROOT / "src")
    env["ASSET_IA_CORPUS_ROOT"] = str(deposited_corpus)
    decision = subprocess.run(
        [
            sys.executable,
            str(REPO_ROOT / "scripts" / "pilot_review_decision.py"),
            "--item-id",
            item_id,
            "--decision",
            "rejeter",
            "--task-id",
            task_id,
            "--checklist",
            str(CHECKLIST_REJETER),
        ],
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )
    assert decision.returncode == 0, decision.stderr
    message = json.loads(decision.stdout)
    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as handle:
        json.dump(message, handle)
        message_path = handle.name
    try:
        dry = subprocess.run(
            [
                sys.executable,
                str(REPO_ROOT / "scripts" / "pilot_review_journal_append.py"),
                "--dry-run",
                "--message",
                message_path,
            ],
            env=env,
            capture_output=True,
            text=True,
            check=False,
        )
        assert dry.returncode == 0, dry.stderr
        assert dry.stdout.strip() == "dry-run ok"
    finally:
        Path(message_path).unlink(missing_ok=True)
    after = preflight_public(deposited_corpus)
    assert after["review_journal"] == before["review_journal"]
    assert after["in_review"] == before["in_review"]