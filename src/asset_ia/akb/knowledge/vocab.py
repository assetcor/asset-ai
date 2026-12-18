"""Vocabulaires fermés du Core Knowledge. ADR-0016, ADR-0007."""

from __future__ import annotations

ITEM_TYPES = frozenset(
    {
        "definition",
        "relation_theorique",
        "methode",
        "formule",
        "limite",
        "resultat_empirique",
        "synthese",
        "parametre_date",
        "regle_operationnelle",
        "composant",
        "sectoriel",
        "comportemental_asset_play",
        "hypothese",
    }
)
NATURES = frozenset(
    {"observation", "hypothese", "resultat", "connaissance_reutilisable"}
)
STATUSES = frozenset(
    {
        "candidate",
        "under_review",
        "validated",
        "contested",
        "deprecated",
        "rejected",
    }
)
VALIDATION_LEVELS = frozenset({"leger", "standard", "fort", "critique"})
CANONICAL_TEXT_LANGUAGE = "fr"
CHECKLIST_KEYS = (
    "provenance",
    "qualite_source",
    "coherence",
    "reproductibilite",
    "limites",
    "date_validite",
    "separation_faits",
)
CHECKLIST_LABELS = {
    "provenance": "Provenance identifiable",
    "qualite_source": "Qualité et pertinence de la source",
    "coherence": "Cohérence logique",
    "reproductibilite": "Reproductibilité des calculs",
    "limites": "Limites, incertitudes, conditions",
    "date_validite": "Date de validité",
    "separation_faits": "Séparation faits, interprétations, hypothèses",
}
CK_RELATION_TYPES = frozenset(
    {
        "defines",
        "depends_on",
        "uses",
        "specializes",
        "part_of",
        "alternative_to",
        "supports",
        "contradicts",
        "supersedes",
        "derived_from",
        "implemented_by",
    }
)
DEPENDENCY_RELATIONS = frozenset({"depends_on", "uses"})
REVALIDATION_QUEUE_OPEN = "ouverte"
REVALIDATION_QUEUE_CLOSED = "fermee"
REVALIDATION_TRIGGERS = frozenset(
    {
        "expiration",
        "retraction",
        "dependency_changed",
        "contradiction",
        "source_updated",
        "reference_test_failed",
        "method_version_changed",
    }
)
LEVEL_PRIORITY = {
    "critique": 1,
    "fort": 2,
    "standard": 3,
    "leger": 4,
}
EVIDENCE_KINDS = frozenset(
    {
        "document",
        "passage",
        "etude_interne",
        "methode_aqe",
        "rapport_asset_play",
        "jeu_de_donnees",
    }
)
EVIDENCE_ROLES = frozenset(
    {"soutient", "contredit", "contexte", "definition", "calcul"}
)
REVIEW_DECISIONS = frozenset(
    {"valider", "rejeter", "complements", "contester", "deprecier"}
)
WAVE1_TYPES = frozenset(
    {
        "definition",
        "methode",
        "formule",
        "limite",
        "parametre_date",
        "regle_operationnelle",
    }
)
SCOPE_TYPES = frozenset(
    {
        "resultat_empirique",
        "synthese",
        "parametre_date",
        "sectoriel",
        "comportemental_asset_play",
    }
)
EXPIRY_TYPES = frozenset({"parametre_date", "sectoriel"})
DEFAULT_LEVEL = {
    "definition": "leger",
    "relation_theorique": "standard",
    "methode": "standard",
    "formule": "standard",
    "limite": "standard",
    "resultat_empirique": "fort",
    "synthese": "fort",
    "parametre_date": "critique",
    "regle_operationnelle": "critique",
    "composant": "standard",
    "sectoriel": "standard",
    "comportemental_asset_play": "fort",
    "hypothese": "leger",
}
NATURES_FOR_TYPE = {
    "definition": frozenset({"connaissance_reutilisable"}),
    "relation_theorique": frozenset({"connaissance_reutilisable"}),
    "methode": frozenset({"connaissance_reutilisable"}),
    "formule": frozenset({"connaissance_reutilisable"}),
    "limite": frozenset({"connaissance_reutilisable"}),
    "resultat_empirique": frozenset({"observation", "resultat"}),
    "synthese": frozenset({"resultat", "connaissance_reutilisable"}),
    "parametre_date": frozenset({"connaissance_reutilisable"}),
    "regle_operationnelle": frozenset({"connaissance_reutilisable"}),
    "composant": frozenset({"connaissance_reutilisable"}),
    "sectoriel": frozenset({"resultat", "connaissance_reutilisable"}),
    "comportemental_asset_play": frozenset({"observation"}),
    "hypothese": frozenset({"hypothese"}),
}
