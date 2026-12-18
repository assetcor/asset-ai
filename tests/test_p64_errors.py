"""Partie 6.4 — vocabulaire fermé des codes d'erreur."""

import pytest

from asset_ia.contracts import catalog_error_codes, load_json, schema_error_codes
from asset_ia.envelope import build_envelope
from asset_ia.errors import CODES, AssetError


GUIDE = (
    {
        "code": "INPUT_INVALID",
        "retry": "never",
        "example": "Identifiant au mauvais préfixe",
    },
    {
        "code": "PRECONDITION_FAILED",
        "retry": "never",
        "example": "Racine unitaire non écartée",
    },
    {
        "code": "INSUFFICIENT_DATA",
        "retry": "after_data",
        "example": "GARCH sur moins d’observations que le seuil",
    },
    {
        "code": "NON_CONVERGENCE",
        "retry": "bounded",
        "example": "Limite de débit d’une API (attente)",
    },
    {
        "code": "OUT_OF_DOMAIN",
        "retry": "never",
        "example": "Gordon avec g supérieur ou égal à r ; constante expirée",
    },
    {
        "code": "AMBIGUOUS_INPUT",
        "retry": "after_clarification",
        "example": "Base de jours non précisée",
    },
)


def test_six_codes_match_guide_envelope_and_python():
    assert catalog_error_codes() == CODES
    assert schema_error_codes() == CODES
    assert catalog_error_codes() == tuple(item["code"] for item in GUIDE)


def test_each_code_has_when_response_retry_example():
    rows = load_json("error_codes.v1.json")["codes"]
    assert len(rows) == 6
    for row, expected in zip(rows, GUIDE):
        assert row["code"] == expected["code"]
        assert row["retry"] == expected["retry"]
        assert row["example"] == expected["example"]
        assert row["when"]
        assert row["response"]


def test_unknown_code_is_refused():
    with pytest.raises(ValueError):
        AssetError("TIMEOUT", "hors vocabulaire")


def test_envelope_rejects_unknown_error_code():
    with pytest.raises(AssetError) as caught:
        build_envelope(
            method_id="f00.placeholder",
            method_version="0",
            inputs_used=[
                {
                    "object_id": "sds-20261118-000001",
                    "version": "1",
                    "as_of": "2026-11-18T00:00:00Z",
                }
            ],
            assumptions=[],
            checks=[],
            warnings=[],
            limitations=[],
            alternatives=[],
            robustness={},
            confidence_status={"status": "non_calculable", "components": {}},
            run_id="run-20261118-000412",
            task_id="task-0041",
            data_class="public",
            error={"code": "TIMEOUT", "cause": "hors vocabulaire"},
        )
    assert caught.value.code == "INPUT_INVALID"
