"""Méthode factice. Aucune formule économique. Sert au squelette (S2.1)."""

from __future__ import annotations

from decimal import Decimal, InvalidOperation

from asset_ia.aqe.spec import MethodSpec, Precondition
from asset_ia.errors import INPUT_INVALID, PRECONDITION_FAILED, AssetError
from asset_ia.values import freeze, reject_floats


def _positive(inputs: dict) -> bool:
    try:
        return Decimal(str(inputs.get("value"))) > 0
    except (InvalidOperation, TypeError, ValueError):
        return False


def _compute(inputs: dict) -> dict:
    raw = inputs.get("value")
    unit = inputs.get("unit")
    if raw is None or not unit:
        raise AssetError(INPUT_INVALID, "value et unit sont obligatoires")
    try:
        amount = Decimal(str(raw))
    except (InvalidOperation, TypeError, ValueError) as error:
        raise AssetError(INPUT_INVALID, "value n'est pas un décimal") from error
    result = freeze({"value": amount, "unit": unit})
    reject_floats(result, "result")
    return result


spec = MethodSpec(
    method_id="aqe.placeholder.identity",
    method_version="0.1",
    family="f00",
    level="N1",
    question="Renvoyer la grandeur fournie, sans la transformer.",
    when_to_use="Vérifier le squelette du moteur.",
    when_not_to_use="Tout calcul économique ou financier.",
    limitations=("Méthode factice. Aucun contenu économique.",),
    alternatives=({"method_id": "aucune", "reason": "squelette uniquement"},),
    implementation_status="verifie",
    preconditions=(
        Precondition(
            test_id="f00.identity.positive",
            blocking=True,
            failure_code=PRECONDITION_FAILED,
            description="La grandeur doit être strictement positive.",
            check=_positive,
            alternative="fournir une grandeur positive",
        ),
    ),
    compute=_compute,
)
