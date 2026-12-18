"""Cadre F20.1 et certificats F20.11.

Un résultat sans certificat n'est pas livré. Les solveurs LP/QP/MILP ne
sont pas branchés : refus explicite. La racine 1D réutilise F1.10 et est
revérifiée hors du solveur.
"""

from __future__ import annotations

from decimal import Decimal
from typing import Callable, List

from asset_ia.aqe.f1.solvers import bisection, brent, newton
from asset_ia.aqe.money import decimal, require_text
from asset_ia.errors import AMBIGUOUS_INPUT, INPUT_INVALID, NON_CONVERGENCE, PRECONDITION_FAILED, AssetError

CLASSES = frozenset({"root_1d", "lp", "qp", "milp", "nlp"})
Fn = Callable[[Decimal], Decimal]


def select_solver(problem_class: str, *, convex=None, linear=None, integer=None) -> str:
    if problem_class == "root_1d":
        return "brent"
    if integer is True:
        return "milp_unwired"
    if linear is True:
        return "lp_unwired"
    if convex is True:
        return "qp_unwired"
    if problem_class in {"lp", "qp", "milp", "nlp"}:
        return f"{problem_class}_unwired"
    raise AssetError(INPUT_INVALID, f"classe de problème inconnue : {problem_class}")


def classify(inputs: dict) -> dict:
    problem_class = require_text(inputs.get("problem_class"), "problem_class", CLASSES)
    convex = inputs.get("convex")
    linear = inputs.get("linear")
    integer = inputs.get("integer")
    solver = select_solver(
        problem_class,
        convex=None if convex is None else bool(convex),
        linear=None if linear is None else bool(linear),
        integer=None if integer is None else bool(integer),
    )
    wired = solver in {"brent", "bisection", "newton"}
    return {
        "value": solver,
        "unit": "1",
        "problem_class": problem_class,
        "wired": wired,
        "tree": "convexite -> linearite -> entiers -> solveur",
    }


def _poly(coefficients: List[Decimal]) -> Fn:
    def fn(x: Decimal) -> Decimal:
        acc = Decimal(0)
        power = Decimal(1)
        for coef in coefficients:
            acc += coef * power
            power *= x
        return acc

    return fn


def _poly_derivative(coefficients: List[Decimal]) -> Fn:
    def fn(x: Decimal) -> Decimal:
        acc = Decimal(0)
        power = Decimal(1)
        for degree, coef in enumerate(coefficients):
            if degree == 0:
                continue
            acc += Decimal(degree) * coef * power
            power *= x
        return acc

    return fn


def _coefficients(inputs: dict) -> List[Decimal]:
    rows = inputs.get("coefficients")
    if not isinstance(rows, list) or len(rows) < 2:
        raise AssetError(INPUT_INVALID, "coefficients : polynôme de degré au moins 1")
    return [decimal(item, f"coefficients[{index}]") for index, item in enumerate(rows)]


def solve_root(inputs: dict) -> dict:
    coefficients = _coefficients(inputs)
    fn = _poly(coefficients)
    solver = inputs.get("solver") or "brent"
    solver = require_text(solver, "solver", {"brent", "bisection", "newton"})
    tol = decimal(inputs.get("tol") or "1e-12", "tol")
    if solver == "newton":
        if inputs.get("start") in (None, ""):
            raise AssetError(AMBIGUOUS_INPUT, "Newton exige start")
        root = newton(fn, _poly_derivative(coefficients), decimal(inputs.get("start"), "start"), tol=tol)
    else:
        if inputs.get("left") in (None, "") or inputs.get("right") in (None, ""):
            raise AssetError(AMBIGUOUS_INPUT, "Brent/bissection exigent left et right")
        left = decimal(inputs.get("left"), "left")
        right = decimal(inputs.get("right"), "right")
        try:
            if solver == "bisection":
                root = bisection(fn, left, right, tol=tol)
            else:
                root = brent(fn, left, right, tol=tol)
        except AssetError as error:
            if error.code == NON_CONVERGENCE and "signe" in error.cause:
                return _infeasible(fn, left, right, solver)
            raise
    residual = fn(root)
    verified = abs(residual) <= tol
    status = "optimal" if verified else "suboptimal"
    if not verified:
        raise AssetError(NON_CONVERGENCE, "résidu hors tolérance après vérification hors solveur")
    return {
        "value": root,
        "unit": "1",
        "status": status,
        "solver": solver,
        "residual": format(residual, "f"),
        "tol": format(tol, "f"),
        "certificate": {
            "verified_outside_solver": verified,
            "residual": format(residual, "f"),
            "parameters": {"solver": solver, "tol": format(tol, "f")},
        },
    }


def _infeasible(fn: Fn, left: Decimal, right: Decimal, solver: str) -> dict:
    fl, fr = fn(left), fn(right)
    raise AssetError(
        PRECONDITION_FAILED,
        f"infaisable : f(left)={format(fl, 'f')} et f(right)={format(fr, 'f')} de même signe ; contraintes en conflit : borne_gauche, borne_droite",
        "élargir l'intervalle ou changer de formulation",
    )


def diagnose_bounds(inputs: dict) -> dict:
    lower = decimal(inputs.get("lower"), "lower")
    upper = decimal(inputs.get("upper"), "upper")
    if lower <= upper:
        return {
            "value": "feasible",
            "unit": "1",
            "status": "feasible",
            "iis": [],
            "certificate": {"verified_outside_solver": True, "residual": "0"},
        }
    return {
        "value": "infeasible",
        "unit": "1",
        "status": "infeasible",
        "iis": ["lower", "upper"],
        "certificate": {
            "verified_outside_solver": True,
            "conflicting_constraints": ["lower", "upper"],
            "lower": format(lower, "f"),
            "upper": format(upper, "f"),
        },
    }


def compute_classify(inputs: dict) -> dict:
    payload = classify(inputs)
    if not payload["wired"]:
        payload["limitations"] = "solveur non branché ; refus plutôt qu'un résultat sans certificat"
    return payload


def compute_root(inputs: dict) -> dict:
    problem = classify({"problem_class": "root_1d"})
    result = solve_root(inputs)
    result["selected_solver"] = problem["value"]
    return result


def compute_bounds(inputs: dict) -> dict:
    return diagnose_bounds(inputs)
