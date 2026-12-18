"""Fiches F19 exposées au moteur. Couche 2, S2.5."""

from asset_ia.aqe.f19 import backtest, confidence, var_es
from asset_ia.aqe.spec import MethodSpec


def _tool(method_id, question, compute, limitations=(), when_not="", alternatives=()):
    return MethodSpec(
        method_id=method_id,
        method_version="0.1",
        family="f19",
        level="N1",
        question=question,
        when_to_use="Mesure ou robustesse d'un résultat AQE.",
        when_not_to_use=when_not or "Hors du domaine documenté de la fiche.",
        limitations=tuple(limitations),
        alternatives=tuple(alternatives),
        implementation_status="verifie",
        preconditions=(),
        compute=compute,
    )


SPECS = (
    _tool(
        "f19.risk.es_historical",
        "Quelle ES historique à ce niveau de couverture ?",
        var_es.compute_es,
        limitations=("L'ES est la mesure principale. Couverture fournie, pas un seuil Bâle interne.",),
        when_not="Pertes négatives ; VaR à additionner.",
        alternatives=({"method_id": "f19.risk.var_historical", "reason": "VaR rapportée, jamais agrégée"},),
    ),
    _tool(
        "f19.risk.var_historical",
        "Quelle VaR historique, rapportée sans agrégation ?",
        var_es.compute_var,
        limitations=("VaR non sous-additive (F19-P02).",),
        alternatives=({"method_id": "f19.risk.es_historical", "reason": "ES mesure principale"},),
    ),
    _tool(
        "f19.risk.add_var",
        "Peut-on additionner des VaR ?",
        var_es.compute_add_var,
        when_not="Toujours : la VaR n'est pas sous-additive.",
        alternatives=({"method_id": "f19.risk.es_historical", "reason": "agrégation par l'ES"},),
    ),
    _tool(
        "f19.backtest.kupiec",
        "La couverture inconditionnelle est-elle rejetée (Kupiec) ?",
        backtest.compute_kupiec,
        limitations=("Seuil χ² à sourcer. Traffic light Bâle non codé (V-AR-03).",),
        when_not="Kupiec seul comme unique backtest (F19-P11).",
    ),
    _tool(
        "f19.backtest.christoffersen",
        "L'indépendance des exceptions est-elle rejetée (Christoffersen) ?",
        backtest.compute_christoffersen,
        limitations=("Seuil χ² à sourcer.",),
    ),
    _tool(
        "f19.robustness.confidence",
        "Quel confidence_status, avec quelles composantes ?",
        confidence.compute,
        limitations=("Jamais résumé en un seul pourcentage.",),
        when_not="Sans n_min paramétré.",
    ),
)
