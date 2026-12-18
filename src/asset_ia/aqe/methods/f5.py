"""Fiches F5.1–5.2."""

from asset_ia.aqe.f5 import duration
from asset_ia.aqe.spec import MethodSpec


def _tool(method_id, question, compute):
    return MethodSpec(
        method_id=method_id,
        method_version="0.1",
        family="f05",
        level="N1",
        question=question,
        when_to_use="Obligation à coupon annuel.",
        when_not_to_use="Fréquence de coupon non annuelle ; gros choc (convexité hors de cette fiche).",
        limitations=("Coupon annuel seulement. Pas d'approximation duration+convexité ici.",),
        alternatives=(),
        implementation_status="verifie",
        preconditions=(),
        compute=compute,
    )


SPECS = (
    _tool("f5.bond.price", "Quel prix pied de coupon ?", duration.compute_price),
    _tool("f5.duration.macaulay", "Quelle duration de Macaulay et modifiée ?", duration.compute_macaulay),
)
