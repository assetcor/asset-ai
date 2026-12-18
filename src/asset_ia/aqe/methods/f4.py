"""Fiches F4 exposées au moteur. F4.13 cataloguée sans formule."""

from __future__ import annotations

from asset_ia.aqe.f4 import behavior
from asset_ia.aqe.spec import MethodSpec


SPECS = (
    MethodSpec(
        method_id="f4.behavior.investors",
        method_version="0.1",
        family="f04",
        level="N1",
        question="Comment décrire le comportement des investisseurs (durée, lots, disposition) ?",
        when_to_use="Rattachement du rapport Asset Play (durée, après lot) à une famille propriétaire.",
        when_not_to_use="Toute demande de chiffre : la formule n'existe pas encore.",
        limitations=("Pas d'effet de disposition calculé. Pas de durée de détention AQE.",),
        alternatives=(),
        implementation_status="specifie",
        preconditions=(),
        compute=behavior.compute,
    ),
)
