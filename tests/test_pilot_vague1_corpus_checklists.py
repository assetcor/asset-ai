"""Worksheets S5.2 sur corpus déposé (chemins connus)."""

from __future__ import annotations

import json
import os
from pathlib import Path

from asset_ia.contracts import validate
from asset_ia.product.pilot_vague1_corpus_checklists import (
    corpus_checklist_status_for_pilot,
    corpus_checklist_status_row,
    signed_checklist_relative_path,
)


def _write_checklist(path: Path, **fields: bool) -> None:
    base = {
        "provenance": False,
        "qualite_source": False,
        "coherence": False,
        "reproductibilite": False,
        "limites": False,
        "date_validite": False,
        "separation_faits": False,
    }
    base.update(fields)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(base), encoding="utf-8")


def test_signed_checklist_relative_path_reads_rules_fiche(tmp_path: Path) -> None:
    rel = "notes/pilot_checklist_complements_biens_hors_energie_label_2026-12-15.json"
    assert signed_checklist_relative_path(
        tmp_path, "ck.inflation.biens_hors_energie_label"
    ) is None
    _write_checklist(
        tmp_path / rel,
        provenance=True,
        qualite_source=True,
        coherence=True,
        reproductibilite=True,
        limites=True,
        date_validite=True,
        separation_faits=True,
    )
    assert signed_checklist_relative_path(
        tmp_path, "ck.inflation.biens_hors_energie_label"
    ) == rel


def test_corpus_checklist_status_row_counts(tmp_path: Path) -> None:
    rel = "notes/pilot_checklist_complements_hicp_euro_area_2026-12-16.json"
    _write_checklist(
        tmp_path / rel,
        provenance=True,
        qualite_source=True,
        coherence=True,
        reproductibilite=True,
        limites=True,
        date_validite=True,
        separation_faits=False,
    )
    row = corpus_checklist_status_row(
        tmp_path, "ck.inflation.hicp_euro_area", order=5
    )
    assert row["present"] is True
    assert row["true_count"] == 6
    assert row["false_count"] == 1
    assert row["all_true"] is False


def test_corpus_checklist_status_payload_matches_contract() -> None:
    raw = os.environ.get("ASSET_IA_CORPUS_ROOT", "")
    if not raw or not Path(raw).is_dir():
        import pytest

        pytest.skip("corpus déposé absent")
    payload = corpus_checklist_status_for_pilot(Path(raw))
    validate("pilot_vague1_corpus_checklists_status.v1.json", payload)