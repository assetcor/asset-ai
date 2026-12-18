"""Pipeline de routage A.4. Le modèle de langage ne choisit pas la formule."""

from __future__ import annotations

from dataclasses import dataclass
from typing import List, Optional, Tuple

from asset_ia.aqe.knowledge_bind import _when_not, find_method_fiche
from asset_ia.aqe.registry import MethodRegistry, default_registry
from asset_ia.aqe.spec import MethodSpec
from asset_ia.errors import AMBIGUOUS_INPUT, PRECONDITION_FAILED, AssetError

# Vocabulaire fermé. Une question hors liste n'est pas interprétée.
# Ordre = classement (étape 4). Les écartées restent dans discarded.
QUESTION_METHODS = {
    "actualiser": ("f1.npv.npv",),
    "taux_interne": ("f1.npv.irr", "f1.npv.mirr"),
    "perpetuite": ("f1.rentes.gordon",),
    "quantile": ("f10.describe.quantile",),
    "regression": ("f10.regression.ols",),
    "simuler_esperance": ("f12.simulation.mean_uniform",),
    "stationnarite": ("f11.stationarity.joint",),
    "risque_queue": ("f19.risk.es_historical", "f19.risk.var_historical"),
    "cout_capital": ("f9.capm.expected_return",),
    "performance": ("f9.performance.sharpe",),
    "duration": ("f5.duration.macaulay",),
    "valoriser_flux": ("f3.dcf.fcff",),
    "ratio": ("f2.ratios.compute",),
    "indice_prix": ("f14.index.price",),
    "elasticite_prix": (
        "f13.elasticity.arc",
        "f13.elasticity.iv",
        "f13.elasticity.panel",
        "f13.elasticity.unidentified",
    ),
}

METHOD_REQUIRED = {
    "f1.npv.npv": ("cashflows", "rate", "timing"),
    "f1.npv.irr": ("cashflows", "timing"),
    "f1.npv.mirr": ("cashflows", "finance_rate", "reinvest_rate"),
    "f1.rentes.gordon": ("next_dividend", "rate", "growth"),
    "f10.describe.quantile": ("values", "missing_policy", "quantile_type"),
    "f10.regression.ols": ("y", "X"),
    "f12.simulation.mean_uniform": ("seed",),
    "f11.stationarity.joint": ("adf_rejects_unit_root", "kpss_rejects_stationary"),
    "f19.risk.es_historical": ("losses", "coverage", "quantile_type", "missing_policy"),
    "f19.risk.var_historical": ("losses", "coverage", "quantile_type", "missing_policy"),
    "f9.capm.expected_return": ("risk_free", "beta", "equity_risk_premium"),
    "f9.performance.sharpe": ("risk_free",),
    "f5.duration.macaulay": ("face", "coupon_rate", "ytm", "maturity", "coupon_frequency"),
    "f3.dcf.fcff": ("cashflows", "rate", "timing", "terminal"),
    "f2.ratios.compute": ("ratio",),
    "f14.index.price": ("formula", "p0", "p1"),
    "f13.elasticity.arc": ("identification_design", "p0", "p1", "q0", "q1"),
    "f13.elasticity.iv": ("identification_design",),
    "f13.elasticity.panel": ("identification_design",),
}


@dataclass(frozen=True)
class RoutePlan:
    spec: MethodSpec
    discarded: Tuple[dict, ...]
    question_kind: str
    missing: Tuple[str, ...] = ()
    fiches_read: Tuple[dict, ...] = ()


def _failed(spec: MethodSpec, inputs: dict):
    for item in spec.preconditions:
        if item.blocking and not item.check(inputs):
            return item
    return None


def _missing_fields(method_id: str, inputs: dict) -> Tuple[str, ...]:
    required = METHOD_REQUIRED.get(method_id, ())
    missing = []
    for field in required:
        if inputs.get(field) in (None, ""):
            missing.append(field)
    return tuple(missing)


def _select_index_formula(inputs: dict) -> Optional[str]:
    timing = inputs.get("index_timing")
    if timing == "expost" and inputs.get("q0") not in (None, "") and inputs.get("q1") not in (None, ""):
        return "fisher"
    if timing == "realtime" and inputs.get("q0") not in (None, ""):
        return "laspeyres"
    if inputs.get("formula"):
        return None
    if inputs.get("q0") not in (None, "") and inputs.get("q1") not in (None, ""):
        return "fisher"
    if inputs.get("q0") not in (None, ""):
        return "laspeyres"
    return None


def plan(
    question_kind: str,
    inputs: dict,
    registry: Optional[MethodRegistry] = None,
    knowledge=None,
) -> RoutePlan:
    if not question_kind:
        raise AssetError(AMBIGUOUS_INPUT, "type de question non précisé")
    candidates = QUESTION_METHODS.get(question_kind)
    if candidates is None:
        raise AssetError(AMBIGUOUS_INPUT, f"type de question hors vocabulaire : {question_kind}")
    payload = dict(inputs)
    if question_kind == "indice_prix":
        inferred = _select_index_formula(payload)
        if inferred and not payload.get("formula"):
            payload["formula"] = inferred
    store = registry or default_registry()
    discarded: List[dict] = []
    fiches_read: List[dict] = []
    last_missing: Tuple[str, ...] = ()
    looked_up = {}
    for method_id in candidates:
        found = find_method_fiche(knowledge, method_id)
        looked_up[method_id] = found
        if found is None:
            continue
        fiches_read.append(
            {
                "method_id": method_id,
                "key": found["item"]["canonical_key"],
                "status": found["item"]["status"],
                "limits": found["version"].get("limits"),
            }
        )
    for method_id in candidates:
        spec = store.get(method_id)
        found = looked_up[method_id]
        if found is not None:
            when_block, _warnings, _limits = _when_not(found["payload"].get("when_not_to_use"))
            if when_block is not None:
                discarded.append(
                    {
                        "method_id": method_id,
                        "reason": when_block.cause,
                        "check_id": "when_not_to_use",
                    }
                )
                continue
        missing = _missing_fields(method_id, payload)
        if missing:
            last_missing = missing
            discarded.append(
                {
                    "method_id": method_id,
                    "reason": "données manquantes : " + ", ".join(missing),
                    "check_id": "inventory",
                }
            )
            continue
        failed = _failed(spec, payload)
        if failed is not None:
            discarded.append(
                {
                    "method_id": method_id,
                    "reason": failed.description,
                    "check_id": failed.test_id,
                }
            )
            continue
        return RoutePlan(
            spec=spec,
            discarded=tuple(discarded),
            question_kind=question_kind,
            missing=(),
            fiches_read=tuple(fiches_read),
        )
    raise AssetError(
        PRECONDITION_FAILED,
        "aucune méthode candidate n'a passé les préconditions"
        + (f" (manquants : {', '.join(last_missing)})" if last_missing else ""),
        discarded[-1]["method_id"] if discarded else None,
    )
