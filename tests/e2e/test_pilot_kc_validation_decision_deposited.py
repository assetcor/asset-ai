"""E2E — message validation KC fiche 1 (dry-run append, sans écriture corpus)."""

from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

from asset_ia.product.hicp_pilot import SCREEN_PATH
from asset_ia.product.pilot_vague1_corpus_checklists import signed_checklist_relative_path

from tests.e2e.pilot_deposited_helpers import deposited_post_e15_gate_clear

REPO_ROOT = Path(__file__).resolve().parents[2]
DECISION = REPO_ROOT / "scripts" / "pilot_kc_validation_decision.py"
APPEND = REPO_ROOT / "scripts" / "pilot_kc_validation_journal_append.py"
from asset_ia.product.pilot_vague1_publication_preflight import VAGUE1_PUBLICATION_SIX_KEYS


@pytest.fixture()
def deposited_corpus():
    root = Path(
        os.environ.get("ASSET_IA_CORPUS_ROOT", "/Users/gab/Documents/asset-ia-corpus")
    )
    if not (root / SCREEN_PATH).is_file():
        pytest.skip("corpus IPCH déposé absent (ASSET_IA_CORPUS_ROOT)")
    return root


def _candidate_key_for_kc_dry_run(corpus_root):
    from asset_ia.product.pilot_vague1_publication_preflight import publication_preflight_payload

    pre = publication_preflight_payload(corpus_root)
    for key in VAGUE1_PUBLICATION_SIX_KEYS:
        row = next(r for r in pre["six_fiches"] if r["canonical_key"] == key)
        if row["status"] != "validated":
            return key
    pytest.skip("toutes les fiches publication sont déjà validées KC")


def test_kc_validation_decision_and_append_dry_run_fiche1(deposited_corpus, tmp_path: Path):
    if not deposited_post_e15_gate_clear(deposited_corpus):
        pytest.skip("corpus pas en état post-E-15 gate clear")
    item_id = _candidate_key_for_kc_dry_run(deposited_corpus)
    rel = signed_checklist_relative_path(deposited_corpus, item_id)
    assert rel is not None
    env = {
        **os.environ,
        "PYTHONPATH": str(REPO_ROOT / "src"),
        "ASSET_IA_CORPUS_ROOT": str(deposited_corpus),
    }
    msg_path = tmp_path / "kc_valider.json"
    result = subprocess.run(
        [
            sys.executable,
            str(DECISION),
            "--item-id",
            item_id,
            "--task-id",
            "task-202612221600",
            "--checklist",
            str(deposited_corpus / rel),
        ],
        capture_output=True,
        text=True,
        env=env,
        check=False,
    )
    assert result.returncode == 0, result.stderr
    message = json.loads(result.stdout)
    assert message["payload"]["decision"] == "valider"
    msg_path.write_text(json.dumps(message, ensure_ascii=False), encoding="utf-8")
    dry = subprocess.run(
        [
            sys.executable,
            str(APPEND),
            "--message",
            str(msg_path),
            "--dry-run",
        ],
        capture_output=True,
        text=True,
        env=env,
        check=False,
    )
    assert dry.returncode == 0, dry.stderr
    assert "dry-run ok" in dry.stdout