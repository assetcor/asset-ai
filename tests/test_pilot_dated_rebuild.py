"""Fiche datée — complète le parcours K (e2e déposé skip si expires_on null en produit)."""

import json
from pathlib import Path

from asset_ia.product.dated_parametre import DATED_KEY, load_dated_parametre_decision
from asset_ia.product.hicp_import import knowledge_payloads


def test_knowledge_payloads_carries_expires_on_when_decision_recorded(
    tmp_path: Path, monkeypatch
):
    decision_path = tmp_path / "dated_parametre_ipch.json"
    decision_path.write_text(
        json.dumps(
            {
                "canonical_key": DATED_KEY,
                "expires_on": "2026-09-30",
                "source": "métadonnées Eurostat lues sur la série déposée",
                "recorded_at": "2026-11-25T09:00:00Z",
            }
        ),
        encoding="utf-8",
    )

    def _dated():
        return load_dated_parametre_decision(path=decision_path)

    monkeypatch.setattr("asset_ia.product.hicp_import.load_dated_parametre_decision", _dated)
    monkeypatch.setattr("asset_ia.product.hicp_pilot.load_dated_parametre_decision", _dated)
    payloads = knowledge_payloads()
    row = next(item for item in payloads if item["canonical_key"] == DATED_KEY)
    assert row["expires_on"] == "2026-09-30"
    assert "Eurostat" in row["limits"]