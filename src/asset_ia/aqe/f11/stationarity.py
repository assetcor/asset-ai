"""Lecture conjointe ADF + KPSS et pipeline F11.14. F11-P03.

Les statistiques peuvent être fournies (rejets déjà obtenus) ou calculées
si la série et les seuils sourcés sont présents. Un test seul ne conclut jamais.
"""

from __future__ import annotations

from asset_ia.aqe.f11 import diagnostics, unitroot
from asset_ia.errors import AMBIGUOUS_INPUT, INPUT_INVALID, AssetError

# ADF H0 : racine unitaire. KPSS H0 : stationnarité.
READINGS = {
    (True, False): "stationary",
    (False, True): "unit_root",
    (False, False): "ambiguous",
    (True, True): "suspected_breaks",
}

CLASSES = {
    "stationary": "arima_on_levels",
    "unit_root": "difference_then_arima",
    "ambiguous": "inconclusive",
    "suspected_breaks": "break_model",
}


def _flag(value: object, label: str) -> bool:
    if value is None:
        raise AssetError(AMBIGUOUS_INPUT, f"{label} manquant")
    if value in {True, False}:
        return bool(value)
    if value in {"true", "false"}:
        return value == "true"
    raise AssetError(INPUT_INVALID, f"{label} doit être un booléen")


def joint_reading(adf_rejects_unit_root: bool, kpss_rejects_stationary: bool) -> str:
    return READINGS[(adf_rejects_unit_root, kpss_rejects_stationary)]


def compute(inputs: dict) -> dict:
    adf = _flag(inputs.get("adf_rejects_unit_root"), "adf_rejects_unit_root")
    kpss = _flag(inputs.get("kpss_rejects_stationary"), "kpss_rejects_stationary")
    label = joint_reading(adf, kpss)
    return {
        "value": label,
        "unit": "1",
        "matrix": {
            "adf_rejects_unit_root": adf,
            "kpss_rejects_stationary": kpss,
            "reading": label,
        },
    }


def _run_unit_roots(inputs: dict):
    if "adf_rejects_unit_root" in inputs or "kpss_rejects_stationary" in inputs:
        return compute(inputs)
    if inputs.get("values") in (None, ""):
        return None
    if inputs.get("adf_critical_value") in (None, "") or inputs.get("kpss_critical_value") in (None, ""):
        return None
    if inputs.get("adf_specification") in (None, "") or inputs.get("kpss_specification") in (None, ""):
        raise AssetError(AMBIGUOUS_INPUT, "spécifications ADF et KPSS obligatoires (F11-P05)")
    if inputs.get("adf_lags") in (None, "") or inputs.get("kpss_lags") in (None, ""):
        raise AssetError(AMBIGUOUS_INPUT, "retards ADF et KPSS obligatoires")
    adf = unitroot.compute_adf(
        {
            "values": inputs["values"],
            "specification": inputs.get("adf_specification"),
            "lags": inputs.get("adf_lags"),
            "critical_value": inputs["adf_critical_value"],
        }
    )
    kpss = unitroot.compute_kpss(
        {
            "values": inputs["values"],
            "specification": inputs.get("kpss_specification"),
            "lags": inputs.get("kpss_lags"),
            "critical_value": inputs["kpss_critical_value"],
        }
    )
    label = joint_reading(adf["rejects_unit_root"], kpss["rejects_stationary"])
    return {
        "value": label,
        "unit": "1",
        "matrix": {
            "adf_rejects_unit_root": adf["rejects_unit_root"],
            "kpss_rejects_stationary": kpss["rejects_stationary"],
            "reading": label,
            "adf_statistic": adf["value"],
            "kpss_statistic": kpss["value"],
        },
    }


def compute_pipeline(inputs: dict) -> dict:
    vintage = inputs.get("vintage")
    if not vintage:
        raise AssetError(AMBIGUOUS_INPUT, "vintage / point-in-time obligatoire (F11-P01)")
    frequency = inputs.get("frequency")
    if not frequency:
        raise AssetError(AMBIGUOUS_INPUT, "fréquence obligatoire (étape 1 du pipeline)")
    integration = _run_unit_roots(inputs)
    reading = integration["value"] if integration else None
    lb = "not_run"
    arch = "not_run"
    if inputs.get("lb_lags") not in (None, "") and inputs.get("lb_critical_value") not in (None, ""):
        if inputs.get("values") in (None, ""):
            raise AssetError(AMBIGUOUS_INPUT, "Ljung-Box exige values")
        box = diagnostics.compute_ljung_box(
            {
                "values": inputs["values"],
                "lags": inputs["lb_lags"],
                "critical_value": inputs["lb_critical_value"],
            }
        )
        lb = "rejects_white_noise" if box["rejects_white_noise"] else "white_noise_not_rejected"
    if inputs.get("arch_lags") not in (None, "") and inputs.get("arch_critical_value") not in (None, ""):
        if inputs.get("values") in (None, ""):
            raise AssetError(AMBIGUOUS_INPUT, "ARCH-LM exige values")
        lm = diagnostics.compute_arch_lm(
            {
                "values": inputs["values"],
                "lags": inputs["arch_lags"],
                "critical_value": inputs["arch_critical_value"],
            }
        )
        arch = "rejects_no_arch" if lm["rejects_no_arch"] else "no_arch_not_rejected"
    discarded = []
    if reading == "ambiguous":
        discarded.append({"method_id": "arima_on_levels", "reason": "ADF+KPSS ambigus"})
    if reading == "unit_root":
        discarded.append({"method_id": "arima_on_levels", "reason": "racine unitaire : travailler en différences"})
    recommended = CLASSES.get(reading) if reading else None
    return {
        "value": reading or "incomplete",
        "unit": "1",
        "steps": {
            "1_frequency": frequency,
            "2_seasonality": "not_run",
            "3_breaks": "not_run",
            "4_integration": reading or "not_run",
            "5_acf": lb,
            "6_arch": arch,
            "7_class": recommended,
        },
        "vintage": vintage,
        "discarded": discarded,
        "matrix": None if integration is None else integration.get("matrix"),
    }
