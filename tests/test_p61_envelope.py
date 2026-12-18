"""Partie 6.1 — schéma de l'enveloppe de résultat."""

import pytest

from asset_ia.contracts import load_json, validate
from asset_ia.envelope import build_envelope
from asset_ia.errors import INPUT_INVALID, AssetError


REQUIRED = [
    "schema_version",
    "method_id",
    "method_version",
    "inputs_used",
    "assumptions",
    "checks",
    "warnings",
    "limitations",
    "alternatives",
    "robustness",
    "confidence_status",
    "run_id",
    "task_id",
    "data_class",
]

ERROR_CODES = [
    "INPUT_INVALID",
    "PRECONDITION_FAILED",
    "INSUFFICIENT_DATA",
    "NON_CONVERGENCE",
    "OUT_OF_DOMAIN",
    "AMBIGUOUS_INPUT",
]


def test_schema_matches_guide_6_1_identity_and_required():
    schema = load_json("result_envelope.v1.json")
    assert schema["$id"] == "contracts/result_envelope.v1.json"
    assert schema["title"] == "ResultEnvelope"
    assert schema["required"] == REQUIRED
    kinds = [item["required"] for item in schema["anyOf"]]
    assert ["result"] in kinds
    assert ["error"] in kinds


def test_schema_enums_match_guide_6_1():
    props = load_json("result_envelope.v1.json")["properties"]
    assert props["error"]["properties"]["code"]["enum"] == ERROR_CODES
    assert props["confidence_status"]["properties"]["status"]["enum"] == [
        "eleve",
        "moyen",
        "faible",
        "non_calculable",
    ]
    assert props["knowledge_ref"]["properties"]["status_at_run"]["enum"] == [
        "none",
        "candidate",
        "under_review",
        "validated",
        "contested",
        "deprecated",
        "rejected",
    ]
    assert props["data_class"]["enum"] == [
        "public",
        "interne",
        "confidentiel",
        "donnees_joueurs",
    ]


def _ok(**overrides):
    envelope = dict(
        method_id="f00.placeholder",
        method_version="0",
        inputs_used=[
            {
                "object_id": "sds-20261118-000001",
                "version": "1",
                "as_of": "2026-11-18T00:00:00Z",
                "hash": "abc",
                "source": "fixture_macro",
            }
        ],
        assumptions=[{"text": "unité fournie", "verified": True}],
        checks=[{"check_id": "unit", "outcome": "passed"}],
        warnings=[],
        limitations=[],
        alternatives=[{"method_id": "f00.other", "reason": "écarté"}],
        robustness={},
        confidence_status={"status": "non_calculable", "components": {}},
        run_id="run-20261118-000412",
        task_id="task-0041",
        data_class="public",
        result={"value": "1.25", "unit": "1"},
        knowledge_ref={
            "key": "ck.method.placeholder",
            "version": "1",
            "status_at_run": "validated",
        },
        parameters_used=[
            {
                "ck_key": "ck.k08.placeholder",
                "version": "1",
                "value": "0",
                "as_of": "2026-11-18T00:00:00Z",
            }
        ],
        manifest_id="man-20261118-000001",
        trace=[{"step": 1}],
    )
    envelope.update(overrides)
    return envelope


def test_envelope_with_result_and_optional_5_3_fields_validates():
    built = build_envelope(**_ok())
    validate("result_envelope.v1.json", built)
    assert "error" not in built
    assert built["knowledge_ref"]["key"].startswith("ck.")
    assert built["parameters_used"][0]["ck_key"].startswith("ck.")


def test_envelope_without_result_or_error_is_refused():
    fields = _ok()
    fields.pop("result")
    with pytest.raises(AssetError) as caught:
        build_envelope(**fields)
    assert caught.value.code == INPUT_INVALID


def test_free_text_field_is_refused():
    built = build_envelope(**_ok())
    built["commentaire"] = "10"
    with pytest.raises(AssetError) as caught:
        validate("result_envelope.v1.json", built)
    assert caught.value.code == INPUT_INVALID
