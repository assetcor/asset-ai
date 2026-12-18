"""Proposition des trois fiches IPCH. Candidate seulement. Pas de chiffre."""

from __future__ import annotations

from asset_ia.aqe.f14.contribution import FORMULA
from asset_ia.aqe.methods.f14 import SPECS
from asset_ia.errors import INPUT_INVALID, PRECONDITION_FAILED, AssetError

METHOD = next(spec for spec in SPECS if spec.method_id == "f14.hicp.annual_contribution")

FICHES = (
    {
        "canonical_key": "ck.inflation.hicp_euro_area",
        "item_type": "definition",
        "nature": "connaissance_reutilisable",
        "statement": (
            "L'IPCH mesure l'évolution des prix à la consommation dans la zone euro "
            "(composition évolutive EA20/EA21), selon la méthodologie Eurostat."
        ),
        "limits": "Définition ; pas une prévision ; pas de causalité.",
        "evidence": ("manuel", "glossaire"),
        "storable": True,
    },
    {
        "canonical_key": "ck.inflation.contribution_to_hicp",
        "item_type": "methode",
        "nature": "connaissance_reutilisable",
        "statement": (
            "Une contribution d'un poste à la variation annuelle de l'IPCH est celle "
            "publiée par la source, ou recalculée par l'AQE sous la même convention. "
            "Le contrôle différentiel n'accepte qu'un écart d'arrondi."
        ),
        "limits": "Pas de soustraction improvisée.",
        "evidence": ("differentiel",),
        "storable": True,
    },
    {
        "canonical_key": "ck.inflation.ea_energy_aat_neig_services_2025_2026",
        "item_type": "parametre_date",
        "nature": "connaissance_reutilisable",
        "statement": (
            "Contributions énergie, alimentation-alcool-tabac, biens industriels hors "
            "énergie et services, janvier 2025 à septembre 2026 : millésime épinglé. "
            "Octobre 2026 est exclu."
        ),
        "limits": "Fixture interdite. La date d'expiration n'est pas fixée.",
        "evidence": ("taux", "contributions"),
        "storable": False,
    },
)


def propose_fiches(evidence: dict, *, status: str = "candidate") -> dict:
    if status != "candidate":
        raise AssetError(PRECONDITION_FAILED, "aucune fiche n'est validée")
    fiches = []
    for spec in FICHES:
        pins = []
        for role in spec["evidence"]:
            row = evidence.get(role) or {}
            path = str(row.get("path") or "").strip()
            digest = str(row.get("content_hash") or "").strip()
            if not path or len(digest) != 64:
                raise AssetError(INPUT_INVALID, f"preuve absente : {role}")
            pins.append({"role": role, "path": path, "content_hash": digest})
        fiches.append(
            {
                "canonical_key": spec["canonical_key"],
                "item_type": spec["item_type"],
                "nature": spec["nature"],
                "status": "candidate",
                "statement": spec["statement"],
                "limits": spec["limits"],
                "evidence": pins,
                "storable": spec["storable"],
                "expires_on": None,
                "block": None if spec["storable"] else "expires_on absent",
            }
        )
    return {
        "status": "candidate",
        "fiches_validated": [],
        "formula": FORMULA,
        "method_id": METHOD.method_id,
        "method_version": METHOD.method_version,
        "fiches": fiches,
    }
