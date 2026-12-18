"""Espérance par Monte Carlo. F12.9 et validation F12.13.

Le générateur PCG64 n'est pas branché. Les tirages viennent d'un compteur
SHA-256, étiqueté comme tel, reproductible à graine égale.

n = (z·σ/ε)² : z et ε (target_se) sont des entrées, jamais des constantes
codées en dur. Réduction de variance : variables antithétiques.
"""

from __future__ import annotations

import hashlib
from decimal import Decimal, ROUND_CEILING

from asset_ia.aqe.money import decimal, require_text
from asset_ia.errors import AMBIGUOUS_INPUT, INSUFFICIENT_DATA, INPUT_INVALID, AssetError

GENERATOR = "sha256_counter"
CLOSED_MEAN = Decimal("0.5")
CLOSED_VARIANCE = Decimal(1) / Decimal(12)
REDUCTIONS = frozenset({"none", "antithetic"})


def unit_draw(seed: str, index: int) -> Decimal:
    digest = hashlib.sha256(f"{seed}:{index}".encode("utf-8")).hexdigest()
    numerator = int(digest[:12], 16)
    return Decimal(numerator) / Decimal(16 ** 12)


def _int_ge(value: object, label: str, minimum: int) -> int:
    number = int(decimal(value, label))
    if isinstance(value, bool) or Decimal(number) != decimal(value, label):
        raise AssetError(INPUT_INVALID, f"{label} doit être un entier")
    if number < minimum:
        raise AssetError(INPUT_INVALID, f"{label} < {minimum}")
    return number


def paths_for_precision(z: Decimal, sigma: Decimal, target_se: Decimal) -> int:
    if target_se <= 0:
        raise AssetError(INPUT_INVALID, "target_se doit être strictement positif")
    if z <= 0 or sigma < 0:
        raise AssetError(INPUT_INVALID, "z et sigma hors domaine pour n_paths")
    raw = (z * sigma / target_se) ** 2
    return int(raw.to_integral_value(rounding=ROUND_CEILING))


def _summarize(draws: list) -> dict:
    n = Decimal(len(draws))
    if n < 2:
        raise AssetError(INSUFFICIENT_DATA, "Monte Carlo : au moins deux chemins")
    total = sum(draws, Decimal(0))
    squares = sum(item * item for item in draws)
    estimate = total / n
    variance = squares / n - estimate * estimate
    if variance < 0:
        variance = Decimal(0)
    error = (variance / n).sqrt()
    return {
        "estimate": estimate,
        "sample_variance": variance,
        "standard_error": error,
        "n_paths": len(draws),
        "closed_form": CLOSED_MEAN,
        "abs_error": abs(estimate - CLOSED_MEAN),
        "variance_abs_error": abs(variance - CLOSED_VARIANCE),
    }


def mean_uniform(n_paths: int, seed: str, reduction: str) -> dict:
    if reduction == "antithetic":
        if n_paths % 2 != 0:
            raise AssetError(INPUT_INVALID, "antithétiques : n_paths doit être pair")
        draws = []
        for index in range(n_paths // 2):
            u = unit_draw(seed, index)
            draws.append((u + (1 - u)) / 2)
        packed = _summarize(draws)
        packed["n_draws"] = n_paths
        packed["n_paths"] = n_paths // 2
        return packed
    draws = [unit_draw(seed, index) for index in range(n_paths)]
    packed = _summarize(draws)
    packed["n_draws"] = n_paths
    return packed


def _resolve_paths(inputs: dict) -> dict:
    if inputs.get("n_paths") not in (None, ""):
        return {"n_paths": _int_ge(inputs["n_paths"], "n_paths", 2), "n_paths_source": "explicit"}
    if inputs.get("target_se") in (None, "") or inputs.get("z") in (None, ""):
        raise AssetError(AMBIGUOUS_INPUT, "n_paths ou (target_se et z) obligatoire")
    sigma = CLOSED_VARIANCE.sqrt()
    if inputs.get("sigma") not in (None, ""):
        sigma = decimal(inputs.get("sigma"), "sigma")
    n_paths = paths_for_precision(
        decimal(inputs.get("z"), "z"),
        sigma,
        decimal(inputs.get("target_se"), "target_se"),
    )
    if n_paths < 2:
        n_paths = 2
    return {"n_paths": n_paths, "n_paths_source": "n=(z*sigma/eps)^2", "sigma": sigma}


def compute(inputs: dict) -> dict:
    if inputs.get("seed") in (None, ""):
        raise AssetError(AMBIGUOUS_INPUT, "graine obligatoire pour un tirage")
    reduction = inputs.get("variance_reduction")
    if reduction in (None, ""):
        reduction = "none"
    else:
        reduction = require_text(reduction, "variance_reduction", REDUCTIONS)
    resolved = _resolve_paths(inputs)
    n_paths = resolved["n_paths"]
    if reduction == "antithetic" and n_paths % 2 != 0:
        n_paths += 1
    seed = str(inputs["seed"])
    result = mean_uniform(n_paths, seed, reduction)
    payload = {
        "value": result["estimate"],
        "unit": "1",
        "closed_form": format(result["closed_form"], "f"),
        "abs_error": format(result["abs_error"], "f"),
        "standard_error": format(result["standard_error"], "f"),
        "sample_variance": format(result["sample_variance"], "f"),
        "closed_variance": format(CLOSED_VARIANCE, "f"),
        "n_paths": str(result["n_paths"]),
        "n_draws": str(result["n_draws"]),
        "n_paths_source": resolved["n_paths_source"],
        "generator": GENERATOR,
        "variance_reduction": reduction,
    }
    if "sigma" in resolved:
        payload["sigma"] = format(resolved["sigma"], "f")
    return payload


def compute_validate(inputs: dict) -> dict:
    if inputs.get("max_abs_error") in (None, ""):
        raise AssetError(AMBIGUOUS_INPUT, "max_abs_error obligatoire pour valider le simulateur")
    limit = decimal(inputs.get("max_abs_error"), "max_abs_error")
    raw = compute(inputs)
    error = decimal(raw["abs_error"], "abs_error")
    passed = error <= limit
    raw["validation"] = "passed" if passed else "failed"
    raw["max_abs_error"] = format(limit, "f")
    return raw
