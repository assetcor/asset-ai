from decimal import Decimal

import pytest

from asset_ia.envelope import build_envelope
from asset_ia.errors import INPUT_INVALID, OUT_OF_DOMAIN, AssetError


def _base(**overrides):
    envelope = dict(
        method_id="f00.placeholder",
        method_version="0",
        inputs_used=[
            {
                "object_id": "doc-2026-000123",
                "version": "1",
                "as_of": "2026-11-16T00:00:00Z",
            }
        ],
        assumptions=[],
        checks=[],
        warnings=[],
        limitations=[],
        alternatives=[],
        robustness={},
        confidence_status={"status": "non_calculable", "components": {}},
        run_id="run-20261116-000412",
        task_id="task-0041",
        data_class="public",
        result={"value": "1.25", "unit": "1"},
    )
    envelope.update(overrides)
    return envelope


def test_result_envelope_is_accepted():
    built = build_envelope(**_base())
    assert built["schema_version"] == "1"
    assert "error" not in built


def test_error_envelope_is_accepted():
    fields = _base()
    fields.pop("result")
    built = build_envelope(
        **fields,
        error={"code": OUT_OF_DOMAIN, "cause": "hors domaine"},
    )
    assert built["error"]["code"] == OUT_OF_DOMAIN


def test_both_result_and_error_are_refused():
    with pytest.raises(AssetError) as caught:
        build_envelope(
            **_base(),
            error={"code": INPUT_INVALID, "cause": "doublon"},
        )
    assert caught.value.code == INPUT_INVALID


def test_float_amount_is_refused():
    with pytest.raises(AssetError) as caught:
        build_envelope(**_base(result={"value": 1.25, "unit": "USD"}))
    assert caught.value.code == INPUT_INVALID


def test_decimal_amount_is_stored_as_string():
    built = build_envelope(**_base(result={"value": Decimal("1.250"), "unit": "USD"}))
    assert built["result"]["value"] == "1.250"


def test_bad_task_prefix_is_refused():
    with pytest.raises(AssetError) as caught:
        build_envelope(**_base(task_id="run-20261116-000412"))
    assert caught.value.code == INPUT_INVALID


def test_free_text_sibling_is_refused():
    fields = _base()
    built_request = build_envelope(**fields)
    built_request["commentaire"] = "le cours vaut 10"
    from asset_ia.contracts import validate

    with pytest.raises(AssetError) as caught:
        validate("result_envelope.v1.json", built_request)
    assert caught.value.code == INPUT_INVALID
