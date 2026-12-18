"""Fiches F9.3 CAPM et F9.6 Sharpe."""

from asset_ia.aqe.f9 import capm, sharpe
from asset_ia.aqe.spec import MethodSpec


def _tool(method_id, question, compute, limitations=(), when_not=""):
    return MethodSpec(
        method_id=method_id,
        method_version="0.1",
        family="f09",
        level="N1",
        question=question,
        when_to_use="Coût du capital ou performance simple.",
        when_not_to_use=when_not or "Hors du domaine documenté de la fiche.",
        limitations=tuple(limitations),
        alternatives=(),
        implementation_status="verifie",
        preconditions=(),
        compute=compute,
    )


SPECS = (
    _tool(
        "f9.capm.expected_return",
        "Quel rendement attendu CAPM ?",
        capm.compute,
        limitations=("La prime de risque est une entrée sourcée, pas une constante.",),
        when_not="Sans prime ; bêta non fourni.",
    ),
    _tool(
        "f9.performance.sharpe",
        "Quel ratio de Sharpe ?",
        sharpe.compute,
        limitations=("Pas de Deflated Sharpe ici (F10.5).",),
        when_not="Sigma nul ; annualisation non précisée.",
    ),
)
