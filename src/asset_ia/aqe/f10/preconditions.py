"""Registre de préconditions F10.4. Le routage ne code pas ces tests à la main."""

from __future__ import annotations

from asset_ia.aqe.f10.series import read_series
from asset_ia.aqe.money import decimal
from asset_ia.errors import INSUFFICIENT_DATA, PRECONDITION_FAILED, AssetError

REGISTRY = {
    "f10.n_min": {
        "failure_code": INSUFFICIENT_DATA,
        "description": "échantillon plus court que le minimum",
    },
    "f10.no_missing": {
        "failure_code": INSUFFICIENT_DATA,
        "description": "valeurs manquantes : comblement silencieux interdit",
    },
    "f10.all_finite": {
        "failure_code": PRECONDITION_FAILED,
        "description": "observation non finie",
    },
}


def run(test_id: str, inputs: dict) -> None:
    spec = REGISTRY.get(test_id)
    if spec is None:
        raise AssetError(PRECONDITION_FAILED, f"précondition absente du registre : {test_id}")
    series = read_series(inputs.get("values"))
    if test_id == "f10.n_min":
        minimum = int(decimal(inputs.get("n_min"), "n_min"))
        n = sum(1 for item in series if item is not None)
        if n < minimum:
            raise AssetError(spec["failure_code"], spec["description"])
        return
    if test_id == "f10.no_missing":
        if any(item is None for item in series):
            raise AssetError(spec["failure_code"], spec["description"])
        return
    if any(item is not None and not item.is_finite() for item in series):
        raise AssetError(spec["failure_code"], spec["description"])


def compute(inputs: dict) -> dict:
    test_id = inputs.get("test_id")
    run(test_id, inputs)
    return {"value": "passed", "unit": "1", "test_id": test_id}
