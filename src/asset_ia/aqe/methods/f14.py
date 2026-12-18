"""Fiches F14.1 et contribution annuelle IPCH (manuel 2024, §8.6.3)."""

from asset_ia.aqe.f14 import contribution, index
from asset_ia.aqe.spec import MethodSpec

SPECS = (
    MethodSpec(
        method_id="f14.hicp.annual_contribution",
        method_version="0.1",
        family="f14",
        level="N1",
        question="Quelle contribution d'un poste au glissement annuel de l'IPCH ?",
        when_to_use="Indices 2015=100 du poste et du total, poids de l'année et de l'année précédente.",
        when_not_to_use="Poids d'une autre année ; indice nul ; glissement traité comme poids fois taux.",
        limitations=(
            "Ribe, manuel IPCH 2024, équations 8.41, 8.42 et 8.4c. "
            "Le produit poids par taux du catalogue 14.7 ne reproduit pas une contribution annuelle chaînée.",
        ),
        alternatives=(),
        implementation_status="verifie",
        preconditions=(),
        compute=contribution.ribe_annual,
    ),
    MethodSpec(
        method_id="f14.index.price",
        method_version="0.1",
        family="f14",
        level="N1",
        question="Quel indice de prix (Laspeyres, Paasche ou Fisher) ?",
        when_to_use="Paniers de prix et quantités fournis.",
        when_not_to_use="Panier de valeur nulle ; longueurs désalignées.",
        limitations=("Choix de formule : temps réel → Laspeyres ; ex post → Fisher (F14.3).",),
        alternatives=(),
        implementation_status="verifie",
        preconditions=(),
        compute=index.compute,
    ),
)
