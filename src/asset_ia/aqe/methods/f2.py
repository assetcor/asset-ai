"""Fiches F2.2–2.5."""

from asset_ia.aqe.f2 import aggregates, ratios
from asset_ia.aqe.spec import MethodSpec


def _tool(method_id, question, compute, limitations=()):
    return MethodSpec(
        method_id=method_id,
        method_version="0.1",
        family="f02",
        level="N1",
        question=question,
        when_to_use="Agrégat ou ratio à définition figée.",
        when_not_to_use="Composante manquante ; dénominateur nul.",
        limitations=tuple(limitations),
        alternatives=(),
        implementation_status="verifie",
        preconditions=(),
        compute=compute,
    )


SPECS = (
    _tool("f2.aggregates.compute", "Quel agrégat (EBITDA, NOPAT, dette nette, FCFF) ?", aggregates.compute),
    _tool("f2.ratios.compute", "Quel ratio de rentabilité, liquidité ou solvabilité ?", ratios.compute),
    _tool("f2.ratios.dupont", "Quelle décomposition de Dupont à 3 facteurs ?", ratios.compute_dupont),
)
