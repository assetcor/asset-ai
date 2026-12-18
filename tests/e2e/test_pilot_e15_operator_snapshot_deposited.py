"""E2E — snapshot opérateur E-15 sur corpus déposé."""

from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

from asset_ia.akb.library.store import ResearchLibrary
from asset_ia.contracts import validate
from asset_ia.loop import AssetIA
from asset_ia.ops.indicators import collect
from asset_ia.product.hicp_pilot import SCREEN_PATH, pilot_governance
from asset_ia.product.pilot_e15_operator_snapshot import operator_e15_snapshot
from asset_ia.product.pilot_e15_playbook_phase import e15_playbook_phase
from asset_ia.product.pilot_hicp_checks_bundle import build_pilot_hicp_checks_bundle

from tests.e2e.pilot_deposited_helpers import deposited_post_e15_gate_clear

REPO_ROOT = Path(__file__).resolve().parents[2]
SCRIPT = REPO_ROOT / "scripts" / "pilot_e15_operator_snapshot.py"


def _corpus_root() -> Path:
    raw = os.environ.get("ASSET_IA_CORPUS_ROOT", "/Users/gab/Documents/asset-ia-corpus")
    return Path(raw)


@pytest.fixture()
def deposited_corpus():
    root = _corpus_root()
    if not (root / SCREEN_PATH).is_file():
        pytest.skip("corpus IPCH déposé absent (ASSET_IA_CORPUS_ROOT)")
    return root


def test_operator_snapshot_aligns_with_checks_bundle(deposited_corpus):
    snapshot = operator_e15_snapshot(deposited_corpus)
    bundle = build_pilot_hicp_checks_bundle(deposited_corpus)
    validate("pilot_e15_operator_snapshot.v1.json", snapshot)
    assert snapshot["corpus"]["e15_status"] == bundle["e15_status"]
    assert snapshot["corpus"]["human_actions"] == bundle["human_actions"]
    assert snapshot["corpus"]["e15_progress"] == bundle["e15_progress"]
    assert snapshot["corpus"]["next_action"] == bundle["next_action"]
    assert snapshot["corpus"]["gate_blocker"]["progress"] == bundle["e15_progress"]
    from asset_ia.product.pilot_e15_status import dated_fiche_parcours_ready

    dated_ready = dated_fiche_parcours_ready()
    assert snapshot["dated_fiche_product"]["import_ready"] is dated_ready
    validate("pilot_e15_playbook_phase.v1.json", snapshot["playbook_phase"])
    post_e15 = deposited_post_e15_gate_clear(deposited_corpus)
    if post_e15:
        assert snapshot["playbook_phase"]["phase"] == "clear"
    else:
        assert snapshot["playbook_phase"]["phase"] == (
            "review_decision" if dated_ready else "dated_fiche"
        )
    assert e15_playbook_phase(deposited_corpus) == snapshot["playbook_phase"]


def test_operator_snapshot_corpus_matches_collect_pilot_hicp(deposited_corpus):
    snapshot = operator_e15_snapshot(deposited_corpus)
    governance = pilot_governance()
    report = collect(
        AssetIA(library=ResearchLibrary(governance)),
        pilot_corpus_root=str(deposited_corpus),
    )
    know = next(row for row in report["domains"] if row["domain"] == "connaissance")
    pilot = know["pilot_hicp"]
    assert pilot["status"] == "ok"
    assert snapshot["corpus"]["e15_status"] == pilot["e15_status"]
    assert snapshot["corpus"]["human_actions"] == pilot["human_actions"]
    assert snapshot["corpus"]["e15_progress"] == pilot["e15_progress"]
    assert snapshot["corpus"]["next_action"] == pilot["next_action"]


def test_operator_snapshot_cli(deposited_corpus):
    env = os.environ.copy()
    env["PYTHONPATH"] = str(REPO_ROOT / "src")
    env["ASSET_IA_CORPUS_ROOT"] = str(deposited_corpus)
    result = subprocess.run(
        [sys.executable, str(SCRIPT)],
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 0, result.stderr
    payload = json.loads(result.stdout)
    validate("pilot_e15_operator_snapshot.v1.json", payload)