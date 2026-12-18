"""VaR et ES historiques. F19.2–19.3.

L'ES est la mesure principale. La VaR est rapportée, jamais additionnée (F19-P02).
Le niveau de couverture est une entrée, pas un seuil Bâle codé en dur (V-AR-03).
"""

from __future__ import annotations

from decimal import Decimal
from typing import List

from asset_ia.aqe.f10.quantile import quantile, require_type
from asset_ia.aqe.f10.series import observed, read_series
from asset_ia.aqe.money import decimal, require_text
from asset_ia.errors import INSUFFICIENT_DATA, INPUT_INVALID, PRECONDITION_FAILED, AssetError


def _losses(inputs: dict) -> List[Decimal]:
    policy = require_text(inputs.get("missing_policy"), "missing_policy", {"refuse", "drop"})
    series = read_series(inputs.get("losses"), "losses")
    sample, _missing = observed(series, policy)
    if any(item < 0 for item in sample):
        raise AssetError(INPUT_INVALID, "pertes : grandeurs positives attendues (perte ≠ rendement)")
    return sample


def historical_var(sample: List[Decimal], coverage: Decimal, qtype: int) -> Decimal:
    if coverage <= 0 or coverage >= 1:
        raise AssetError(INPUT_INVALID, "coverage hors (0, 1)")
    return quantile(sample, coverage, qtype)


def historical_es(sample: List[Decimal], var: Decimal) -> Decimal:
    tail = [item for item in sample if item >= var]
    if not tail:
        return var
    return sum(tail, Decimal(0)) / Decimal(len(tail))


def compute_es(inputs: dict) -> dict:
    sample = _losses(inputs)
    if len(sample) < 2:
        raise AssetError(INSUFFICIENT_DATA, "ES : au moins deux observations")
    coverage = decimal(inputs.get("coverage"), "coverage")
    qtype = require_type(inputs.get("quantile_type"))
    var = historical_var(sample, coverage, qtype)
    es = historical_es(sample, var)
    tail_n = sum(1 for item in sample if item >= var)
    return {
        "value": es,
        "unit": inputs.get("unit") or "1",
        "es": format(es, "f"),
        "var": format(var, "f"),
        "primary": "es",
        "coverage": format(coverage, "f"),
        "quantile_type": str(qtype),
        "n": str(len(sample)),
        "tail_n": str(tail_n),
        "method": "historical",
    }


def compute_var(inputs: dict) -> dict:
    payload = compute_es(inputs)
    payload["value"] = decimal(payload["var"], "var")
    payload["primary"] = "var_reported_not_aggregated"
    return payload


def compute_add_var(_inputs: dict) -> dict:
    raise AssetError(
        PRECONDITION_FAILED,
        "la VaR n'est pas sous-additive : jamais additionnée (F19-P02)",
        "ES (f19.risk.es_historical)",
    )
