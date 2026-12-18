"""Interpolation de courbe. F1.6, F1-P19, F1-P20.

Par défaut : log-linéaire sur les facteurs d'actualisation.
L'interpolation linéaire sur les taux n'est pas offerte.
"""

from __future__ import annotations

from decimal import Decimal

from asset_ia.aqe.money import decimal
from asset_ia.errors import INPUT_INVALID, OUT_OF_DOMAIN, PRECONDITION_FAILED, AssetError


def _knots(inputs: dict) -> list:
    rows = inputs.get("knots")
    if not isinstance(rows, list) or len(rows) < 2:
        raise AssetError(INPUT_INVALID, "knots exige au moins deux points {t, df}")
    points = []
    for index, row in enumerate(rows):
        if not isinstance(row, dict):
            raise AssetError(INPUT_INVALID, f"knots[{index}] illisible")
        time = decimal(row.get("t"), f"knots[{index}].t")
        factor = decimal(row.get("df"), f"knots[{index}].df")
        if factor <= 0:
            raise AssetError(INPUT_INVALID, "facteur d'actualisation hors domaine")
        points.append((time, factor))
    points.sort(key=lambda item: item[0])
    for left, right in zip(points, points[1:]):
        if left[0] == right[0]:
            raise AssetError(INPUT_INVALID, "nœuds de courbe dupliqués")
    return points


def log_linear_df(points: list, time: Decimal) -> Decimal:
    first, last = points[0][0], points[-1][0]
    if time < first or time > last:
        raise AssetError(OUT_OF_DOMAIN, "extrapolation hors courbe observée")
    for left, right in zip(points, points[1:]):
        t0, df0 = left
        t1, df1 = right
        if t0 <= time <= t1:
            if time == t0:
                return df0
            if time == t1:
                return df1
            weight = (time - t0) / (t1 - t0)
            log_df = (1 - weight) * df0.ln() + weight * df1.ln()
            return log_df.exp()
    raise AssetError(PRECONDITION_FAILED, "nœud de courbe introuvable")


def implied_forward(df_left: Decimal, df_right: Decimal, delta: Decimal) -> Decimal:
    if delta <= 0:
        raise AssetError(INPUT_INVALID, "intervalle forward nul")
    return df_left / df_right - 1


def compute(inputs: dict) -> dict:
    points = _knots(inputs)
    time = decimal(inputs.get("t"), "t")
    factor = log_linear_df(points, time)
    return {"value": factor, "unit": "1", "method": "log_linear_df"}
