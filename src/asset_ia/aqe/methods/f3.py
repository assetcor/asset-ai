"""Fiches F3.2 DCF."""

from asset_ia.aqe.f3 import dcf
from asset_ia.aqe.spec import MethodSpec

SPECS = (
    MethodSpec(
        method_id="f3.dcf.fcff",
        method_version="0.1",
        family="f03",
        level="N2",
        question="Quelle valeur d'entreprise par DCF FCFF ?",
        when_to_use="Flux prévisibles fournis, g < r.",
        when_not_to_use="Entreprise sans flux prévisibles ; g >= r.",
        limitations=("Seuil de part de VT non interne : tv_share_alert à sourcer (V-AR-03).",),
        alternatives=({"method_id": "f1.rentes.gordon", "reason": "perpétuité seule, sans horizon explicite"},),
        implementation_status="verifie",
        preconditions=(),
        compute=dcf.compute,
    ),
)
