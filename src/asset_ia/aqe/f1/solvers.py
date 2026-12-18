"""Solveurs de racines. F1.10. Aucune optimisation (F20)."""

from __future__ import annotations

from decimal import Decimal
from typing import Callable

from asset_ia.aqe.money import TWELVE, decimal
from asset_ia.errors import INPUT_INVALID, NON_CONVERGENCE, AssetError

Fn = Callable[[Decimal], Decimal]


def bisection(
    fn: Fn,
    left: Decimal,
    right: Decimal,
    *,
    tol: Decimal = TWELVE,
    max_iter: int = 80,
) -> Decimal:
    a = decimal(left, "left")
    b = decimal(right, "right")
    if a == b:
        raise AssetError(INPUT_INVALID, "intervalle de solveur vide")
    if a > b:
        a, b = b, a
    fa, fb = fn(a), fn(b)
    if fa == 0:
        return a
    if fb == 0:
        return b
    if fa * fb > 0:
        raise AssetError(NON_CONVERGENCE, "pas de changement de signe")
    for _ in range(max_iter):
        mid = (a + b) / 2
        fm = fn(mid)
        if fm == 0 or abs(b - a) <= tol:
            return mid
        if fa * fm <= 0:
            b, fb = mid, fm
        else:
            a, fa = mid, fm
    raise AssetError(NON_CONVERGENCE, "bissection non convergée")


def brent(
    fn: Fn,
    left: Decimal,
    right: Decimal,
    *,
    tol: Decimal = TWELVE,
    max_iter: int = 80,
) -> Decimal:
    a = decimal(left, "left")
    b = decimal(right, "right")
    fa, fb = fn(a), fn(b)
    if fa == 0:
        return a
    if fb == 0:
        return b
    if fa * fb > 0:
        raise AssetError(NON_CONVERGENCE, "pas de changement de signe")
    if abs(fa) < abs(fb):
        a, b, fa, fb = b, a, fb, fa
    c, fc = a, fa
    d = b - a
    e = d
    for _ in range(max_iter):
        if fb == 0 or abs(b - a) <= tol:
            return b
        if abs(fa) < abs(fb):
            a, b, c = b, a, b
            fa, fb, fc = fb, fa, fb
        two = Decimal(2)
        m = (c - b) / two
        if abs(e) > tol and abs(fa) > abs(fb):
            s = fb / fa
            if a == c:
                p = two * m * s
                q = 1 - s
            else:
                q = fa / fc
                r = fb / fc
                p = s * (two * m * q * (q - r) - (b - a) * (r - 1))
                q = (q - 1) * (r - 1) * (s - 1)
            if p > 0:
                q = -q
            p = abs(p)
            if two * p < min(abs(e * q), abs(m * q) * 3 - tol * abs(q)):
                e, d = d, p / q
            else:
                d, e = m, m
        else:
            d, e = m, m
        a, fa = b, fb
        if abs(d) > tol:
            b = b + d
        else:
            b = b + (tol if m > 0 else -tol)
        fb = fn(b)
        if fb * fc > 0:
            c, fc = a, fa
            d = b - a
            e = d
    raise AssetError(NON_CONVERGENCE, "Brent non convergé")


def newton(
    fn: Fn,
    derivative: Fn,
    start: Decimal,
    *,
    tol: Decimal = TWELVE,
    max_iter: int = 40,
) -> Decimal:
    x = decimal(start, "start")
    for _ in range(max_iter):
        fx = fn(x)
        if abs(fx) <= tol:
            return x
        slope = derivative(x)
        if slope == 0:
            raise AssetError(NON_CONVERGENCE, "dérivée nulle")
        x = x - fx / slope
    raise AssetError(NON_CONVERGENCE, "Newton non convergé")
