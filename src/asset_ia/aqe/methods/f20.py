"""Fiches F20.1 / F20.11."""

from asset_ia.aqe.f20 import solve
from asset_ia.aqe.spec import MethodSpec


def _tool(method_id, question, compute, limitations=()):
    return MethodSpec(
        method_id=method_id,
        method_version="0.1",
        family="f20",
        level="N1",
        question=question,
        when_to_use="Résolution certifiée.",
        when_not_to_use="Résultat sans certificat.",
        limitations=tuple(limitations),
        alternatives=(),
        implementation_status="verifie",
        preconditions=(),
        compute=compute,
    )


SPECS = (
    _tool(
        "f20.classify.solver",
        "Quel solveur selon l'arbre convexité / linéarité / entiers ?",
        solve.compute_classify,
        limitations=("LP/QP/MILP non branchés : le nom est renvoyé, pas une solution.",),
    ),
    _tool(
        "f20.root.certified",
        "Quelle racine 1D, avec certificat et vérification hors solveur ?",
        solve.compute_root,
        limitations=("Polynôme à coefficients explicites.",),
    ),
    _tool(
        "f20.diagnose.bounds",
        "Ces bornes sont-elles infaisables, et quelles contraintes conflictuent ?",
        solve.compute_bounds,
    ),
)
