"""OLS. F10.6, Gauss-Markov. Pas de diagnostic causal ici."""

from __future__ import annotations

from decimal import Decimal
from typing import List, Optional

from asset_ia.aqe.f10.series import read_series
from asset_ia.aqe.money import decimal
from asset_ia.errors import INSUFFICIENT_DATA, INPUT_INVALID, NON_CONVERGENCE, AssetError


def _matrix(rows: object) -> List[List[Decimal]]:
    if not isinstance(rows, list) or not rows:
        raise AssetError(INPUT_INVALID, "X exige une liste de lignes")
    matrix = []
    width = None
    for index, row in enumerate(rows):
        if not isinstance(row, (list, tuple)):
            raise AssetError(INPUT_INVALID, f"X[{index}] illisible")
        line = [decimal(item, f"X[{index}][{col}]") for col, item in enumerate(row)]
        if width is None:
            width = len(line)
        if len(line) != width:
            raise AssetError(INPUT_INVALID, "X : lignes de largeurs différentes")
        matrix.append(line)
    return matrix


def _augment(x: List[List[Decimal]]) -> List[List[Decimal]]:
    return [[Decimal(1)] + row for row in x]


def _transpose(matrix: List[List[Decimal]]) -> List[List[Decimal]]:
    return [list(col) for col in zip(*matrix)]


def _dot(a: List[List[Decimal]], b: List[List[Decimal]]) -> List[List[Decimal]]:
    cols = _transpose(b)
    return [[sum(x * y for x, y in zip(row, col)) for col in cols] for row in a]


def _solve(a: List[List[Decimal]], b: List[Decimal]) -> List[Decimal]:
    n = len(a)
    m = [row[:] + [b[i]] for i, row in enumerate(a)]
    for col in range(n):
        pivot = col
        for row in range(col + 1, n):
            if abs(m[row][col]) > abs(m[pivot][col]):
                pivot = row
        if m[pivot][col] == 0:
            raise AssetError(NON_CONVERGENCE, "X'X non inversible")
        m[col], m[pivot] = m[pivot], m[col]
        scale = m[col][col]
        m[col] = [item / scale for item in m[col]]
        for row in range(n):
            if row == col:
                continue
            factor = m[row][col]
            m[row] = [left - factor * right for left, right in zip(m[row], m[col])]
    return [m[i][n] for i in range(n)]


def _inverse(a: List[List[Decimal]]) -> List[List[Decimal]]:
    n = len(a)
    columns = []
    for index in range(n):
        eye = [Decimal(0)] * n
        eye[index] = Decimal(1)
        columns.append(_solve(a, eye))
    return _transpose(columns)


def _durbin_watson(resid: List[Decimal]) -> Optional[Decimal]:
    if len(resid) < 2:
        return None
    num = sum((resid[i] - resid[i - 1]) ** 2 for i in range(1, len(resid)))
    den = sum(item ** 2 for item in resid)
    if den == 0:
        return None
    return num / den


def vif(x: List[List[Decimal]], *, skip_first: bool = False) -> List[Optional[Decimal]]:
    width = len(x[0])
    scores: List[Optional[Decimal]] = []
    for col in range(width):
        if skip_first and col == 0:
            scores.append(None)
            continue
        y = [row[col] for row in x]
        others = [[row[j] for j in range(width) if j != col] for row in x]
        if not others[0]:
            scores.append(Decimal(1))
            continue
        try:
            aux = ols(y, others)
        except AssetError:
            scores.append(None)
            continue
        r2 = aux["r_squared"]
        if r2 >= 1:
            scores.append(None)
            continue
        scores.append(Decimal(1) / (Decimal(1) - r2))
    return scores


def ols(y: List[Decimal], x: List[List[Decimal]]) -> dict:
    if len(y) != len(x):
        raise AssetError(INPUT_INVALID, "y et X de longueurs différentes")
    if len(y) <= len(x[0]):
        raise AssetError(INSUFFICIENT_DATA, "OLS : plus de coefficients que d'observations")
    xt = _transpose(x)
    xtx = _dot(xt, x)
    xty = [sum(a * b for a, b in zip(row, y)) for row in xt]
    beta = _solve(xtx, xty)
    fitted = [sum(coef * val for coef, val in zip(beta, row)) for row in x]
    resid = [obs - fit for obs, fit in zip(y, fitted)]
    n = len(y)
    k = len(x[0])
    y_mean = sum(y, Decimal(0)) / Decimal(n)
    sst = sum((obs - y_mean) ** 2 for obs in y)
    ssr = sum(item ** 2 for item in resid)
    r2 = Decimal(1) - ssr / sst if sst != 0 else Decimal(1)
    df = n - k
    sigma2 = ssr / Decimal(df)
    xtx_inv = _inverse(xtx)
    std_error = []
    for index in range(k):
        diag = xtx_inv[index][index]
        if diag < 0:
            diag = Decimal(0)
        std_error.append((sigma2 * diag).sqrt())
    r2_adj = Decimal(1) - (Decimal(1) - r2) * Decimal(n - 1) / Decimal(df)
    return {
        "beta": beta,
        "fitted": fitted,
        "residuals": resid,
        "r_squared": r2,
        "r_squared_adj": r2_adj,
        "sigma2": sigma2,
        "std_error": std_error,
        "durbin_watson": _durbin_watson(resid),
        "n": n,
        "k": k,
    }


def compute(inputs: dict) -> dict:
    y_series = read_series(inputs.get("y"), "y")
    if any(item is None for item in y_series):
        raise AssetError(INSUFFICIENT_DATA, "valeurs manquantes : comblement silencieux interdit")
    y = [item for item in y_series if item is not None]
    intercept = inputs.get("intercept", True) is True
    x = _matrix(inputs.get("X"))
    if intercept:
        x = _augment(x)
    result = ols(y, x)
    scores = vif(x, skip_first=intercept)
    payload = {
        "value": result["beta"][0],
        "unit": inputs.get("unit") or "1",
        "beta": [format(item, "f") for item in result["beta"]],
        "std_error": [format(item, "f") for item in result["std_error"]],
        "r_squared": format(result["r_squared"], "f"),
        "r_squared_adj": format(result["r_squared_adj"], "f"),
        "n": str(result["n"]),
        "vif": [None if item is None else format(item, "f") for item in scores],
    }
    payload["durbin_watson"] = (
        format(result["durbin_watson"], "f") if result["durbin_watson"] is not None else "undefined"
    )
    return payload
