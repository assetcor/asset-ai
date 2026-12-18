"""Import des règles du premier rapport. Candidate seulement."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Optional

from asset_ia.aqe.golden import CASE_PREFIX, case_hash, resolve_case
from asset_ia.aqe.methods.f14 import SPECS
from asset_ia.errors import INPUT_INVALID, PRECONDITION_FAILED, AssetError
from asset_ia.product.dated_parametre import load_dated_parametre_decision
from asset_ia.product.hicp_fiches import FICHES

METHOD = next(spec for spec in SPECS if spec.method_id == "f14.hicp.annual_contribution")
GOLDEN = f"{CASE_PREFIX}f14.hicp.annual_contribution.json"
DIFFERENTIAL = {
    "path": "sd/controle_differentiel_2026-11-25.json",
    "hash": "9422b9025307230551762435ffbf1f2bb87dca44f0fee024ea3afd49954f2869",
}
TITLES = {
    "ck.inflation.hicp_euro_area": ("IPCH zone euro", "Euro area HICP"),
    "ck.inflation.contribution_to_hicp": ("Contribution à l'IPCH", "Contribution to the HICP"),
    "ck.inflation.ea_energy_aat_neig_services_2025_2026": (
        "Contributions IPCH 2025-2026",
        "HICP contributions 2025-2026",
    ),
}

THEME_PATH = Path(__file__).resolve().parents[3] / "docs" / "produit" / "theme.json"
THEME_ONLY = frozenset(
    {
        "ck.inflation.no_causality",
        "ck.inflation.no_recommendation",
    }
)


def theme_rules(theme: dict) -> list:
    components = theme["components"]
    rows = (
        (
            "ck.inflation.cutoff_september_2026",
            "Coupure de la série IPCH",
            "HICP series cutoff",
            theme["cutoff_rule"],
            "Règle de périmètre.",
        ),
        (
            "ck.inflation.classification_break",
            "Rupture de classification IPCH",
            "HICP classification break",
            theme["classification"]["on_break"],
            "La rupture se signale. Elle ne se lisse pas.",
        ),
        (
            "ck.inflation.biens_hors_energie_label",
            "Libellé biens hors énergie",
            "Non-energy goods label",
            components["biens_hors_energie"]["note"],
            "Agrégat d'affichage. Pas l'inflation hors énergie d'Eurostat.",
        ),
        (
            "ck.inflation.non_energy_components_label",
            "Libellé des composantes non énergétiques",
            "Non-energy components label",
            components["ipch_hors_energie"]["note"],
            "Somme des trois contributions. Pas l'agrégat Eurostat hors énergie.",
        ),
        (
            "ck.inflation.no_causality",
            "Registre descriptif",
            "Descriptive register",
            theme["causality"],
            "Aucune causalité n'est affirmée.",
        ),
        (
            "ck.inflation.no_recommendation",
            "Aucune recommandation",
            "No recommendation",
            theme["a08"],
            "Pas de conseil sur un instrument.",
        ),
    )
    fiches = []
    for key, title_fr, title_en, statement, limits in rows:
        text = str(statement or "").strip()
        if not text:
            raise AssetError(INPUT_INVALID, f"règle vide : {key}")
        fiches.append(
            {
                "canonical_key": key,
                "item_type": "regle_operationnelle",
                "nature": "connaissance_reutilisable",
                "title_fr": title_fr,
                "title_en": title_en,
                "statement": text,
                "limits": limits,
            }
        )
    return fiches


def knowledge_payloads() -> list:
    dated_decision = load_dated_parametre_decision()
    payloads = []
    for spec in FICHES:
        title_fr, title_en = TITLES[spec["canonical_key"]]
        row = {
            "canonical_key": spec["canonical_key"],
            "item_type": spec["item_type"],
            "nature": spec["nature"],
            "title_fr": title_fr,
            "title_en": title_en,
            "statement": spec["statement"],
            "limits": spec["limits"],
        }
        if spec["item_type"] == "methode":
            path = resolve_case(GOLDEN)
            row["type_payload"] = {
                "method_id": METHOD.method_id,
                "method_version": METHOD.method_version,
                "golden_tests": [{"path": GOLDEN, "hash": case_hash(path)}],
                "differential": dict(DIFFERENTIAL),
            }
        if spec["item_type"] == "parametre_date":
            row["scope"] = {"period": "2025-01/2026-09"}
            if dated_decision is not None:
                row["expires_on"] = dated_decision["expires_on"]
                row["limits"] = (
                    f"{spec['limits']} Source de l'échéance : {dated_decision['source']}"
                )
        payloads.append(row)
    return payloads


def load_theme_rules() -> list:
    theme = json.loads(THEME_PATH.read_text(encoding="utf-8"))
    return theme_rules(theme)


def theme_only_status(knowledge) -> dict:
    """Règles du thème sans passage externe. Elles restent candidates."""
    rows = []
    for key in sorted(THEME_ONLY):
        item = knowledge.items.get(key)
        if item is None:
            raise AssetError(PRECONDITION_FAILED, f"règle thème absente : {key}")
        if item["status"] != "candidate":
            raise AssetError(PRECONDITION_FAILED, f"règle thème hors candidate : {key}")
        links = [row for row in knowledge.evidence.values() if row["item_id"] == key]
        if links:
            raise AssetError(PRECONDITION_FAILED, f"règle thème avec preuve inventée : {key}")
        rows.append(
            {
                "canonical_key": key,
                "status": "candidate",
                "evidence": [],
                "reason": "règle du thème ; aucun passage externe",
            }
        )
    return {"theme_only": rows, "fiches_validated": []}


def import_candidates(knowledge, fiches: list) -> dict:
    created = []
    blocked = []
    for fiche in fiches:
        if fiche.get("status", "candidate") != "candidate":
            raise AssetError(PRECONDITION_FAILED, "aucune fiche importée n'est validée")
        if fiche.get("item_type") == "parametre_date" and not fiche.get("expires_on"):
            blocked.append(
                {"canonical_key": fiche["canonical_key"], "block": "expires_on absent"}
            )
            continue
        item = knowledge.create_item(
            actor="investigation",
            canonical_key=fiche["canonical_key"],
            item_type=fiche["item_type"],
            nature=fiche["nature"],
            title_fr=fiche["title_fr"],
            title_en=fiche["title_en"],
            statement=fiche["statement"],
            limits=fiche.get("limits"),
            scope=fiche.get("scope"),
            type_payload=fiche.get("type_payload"),
            expires_on=fiche.get("expires_on"),
            status="candidate",
        )
        if item["status"] != "candidate":
            raise AssetError(PRECONDITION_FAILED, "import hors candidate")
        created.append(item["canonical_key"])
    return {"created": created, "blocked": blocked, "fiches_validated": []}


def link_imported_evidence(
    knowledge, definition_document: dict, glossary_document: Optional[dict] = None
) -> dict:
    links = [
        (
            "ck.inflation.contribution_to_hicp",
            "methode_aqe",
            METHOD.method_id,
            METHOD.method_version,
            "calcul",
        ),
        (
            "ck.inflation.hicp_euro_area",
            "document",
            definition_document["document_id"],
            definition_document["current_version_id"],
            "definition",
        ),
    ]
    if glossary_document is not None:
        links.append(
            (
                "ck.inflation.hicp_euro_area",
                "document",
                glossary_document["document_id"],
                glossary_document["current_version_id"],
                "soutient",
            )
        )
    linked = []
    for key, kind, target_id, target_version, role in tuple(links):
        evidence = knowledge.attach_evidence(
            key,
            actor="investigation",
            evidence_kind=kind,
            target_id=target_id,
            target_version=target_version,
            role=role,
        )
        if knowledge.items[key]["status"] != "candidate":
            raise AssetError(PRECONDITION_FAILED, "preuve posée hors candidate")
        linked.append(evidence["evidence_id"])
    return {"linked": linked, "fiches_validated": []}
