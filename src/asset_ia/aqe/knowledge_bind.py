"""Lien AQE ↔ fiche Core Knowledge. ADR-0010 ; S6.3 paramètres datés."""

from __future__ import annotations

from typing import Optional

from asset_ia.akb.knowledge.retrieve import get_item, reference_date
from asset_ia.akb.knowledge.store import CoreKnowledge
from asset_ia.akb.knowledge.vocab import DEFAULT_LEVEL
from asset_ia.errors import (
    AMBIGUOUS_INPUT,
    INPUT_INVALID,
    OUT_OF_DOMAIN,
    PRECONDITION_FAILED,
    AssetError,
)

METHOD_TYPES = frozenset({"methode", "formule"})
PARAM_TYPES = frozenset({"parametre_date", "regle_operationnelle"})
LIMIT_TYPE = "limite"
GRAVITY = frozenset({"critique", "elevee", "moyenne"})
LINK_RELATIONS = frozenset({"depends_on", "uses"})


def find_method_fiche(knowledge: Optional[CoreKnowledge], method_id: str) -> Optional[dict]:
    if knowledge is None:
        return None
    hits = []
    for item in knowledge.items.values():
        if item["item_type"] not in METHOD_TYPES:
            continue
        version = knowledge.versions[item["current_version_id"]]
        payload = version.get("type_payload") or {}
        if payload.get("method_id") == method_id:
            hits.append((item, version, payload))
    if len(hits) > 1:
        keys = " | ".join(sorted(row[0]["canonical_key"] for row in hits))
        raise AssetError(
            AMBIGUOUS_INPUT,
            "plusieurs fiches pour cette méthode AQE",
            alternative=keys,
        )
    if not hits:
        return None
    item, version, payload = hits[0]
    card = get_item(knowledge, item["canonical_key"], actor="aqe")
    return {"item": item, "version": version, "payload": payload, "card": card}


def bind_knowledge(
    knowledge: Optional[CoreKnowledge],
    method_id: str,
    method_version: str,
    as_of: Optional[object] = None,
    registry=None,
) -> dict:
    empty = {
        "knowledge_ref": None,
        "warnings": [],
        "limitations": [],
        "alternatives": [],
        "assumptions": [],
        "parameters_used": None,
        "block": None,
    }
    found = find_method_fiche(knowledge, method_id)
    if found is None:
        if knowledge is not None:
            empty["warnings"] = ["méthode sans fiche liée"]
        return empty
    item, version, payload = found["item"], found["version"], found["payload"]
    card = found["card"]
    if registry is not None and method_id in registry:
        registry.link(
            method_id,
            ck_key=item["canonical_key"],
            ck_version=version["version_label"],
            method_version=str(payload.get("method_version") or method_version),
        )
    warnings = []
    for note in card.get("warnings") or []:
        if note == "alerte de revalidation ouverte" and note not in warnings:
            warnings.append(note)
    status = item["status"]
    if status != "validated":
        warnings.append("fiche knowledge non validée ; exécution marquée")
    if status == "under_review":
        warnings.append("fiche en revalidation")
    if status in {"deprecated", "rejected"}:
        warnings.append("fiche hors usage courant")
    documented = payload.get("method_version")
    if documented is not None and str(documented) != str(method_version):
        warnings.append("version AQE distincte de la version documentée sur la fiche")
    limitations = _text_limits(version)
    assumptions = _assumptions(payload)
    alternatives = []
    day = None if as_of in (None, "") else reference_date(as_of)
    parameters = []
    block = None
    for relation in knowledge.relations.values():
        other_id = _other(relation, item["canonical_key"])
        if other_id is None:
            continue
        other = knowledge.items[other_id]
        if relation["relation"] == "alternative_to":
            if other["item_type"] in METHOD_TYPES:
                alternatives.append(_alternative(knowledge, other, relation))
            continue
        if relation["relation"] not in LINK_RELATIONS:
            continue
        if other["item_type"] == LIMIT_TYPE:
            card = knowledge.versions[other["current_version_id"]]
            warnings.append(f"{other['canonical_key']}: {card['statement']}")
            continue
        if other["item_type"] not in PARAM_TYPES:
            continue
        if relation["from_item"] != item["canonical_key"]:
            continue
        card = get_item(knowledge, other["canonical_key"], actor="aqe", as_of=day)
        row = {
            "ck_key": card["canonical_key"],
            "version": card["version_label"],
            "status": card["status"],
            "expires_on": card.get("expires_on"),
            "as_of": None if day is None else day.isoformat(),
            "level": DEFAULT_LEVEL[other["item_type"]],
        }
        parameters.append(row)
        expired = "expirée à la date de référence" in (card.get("warnings") or [])
        if row["status"] not in {"validated", "contested"}:
            block = AssetError(
                PRECONDITION_FAILED,
                "ADR-0010 : paramètre critique non validated",
            )
            continue
        if expired or row["status"] == "contested":
            if row["level"] == "critique":
                cause = (
                    "paramètre critique contesté"
                    if row["status"] == "contested"
                    else "paramètre critique expiré"
                )
                block = AssetError(OUT_OF_DOMAIN, cause)
            elif expired:
                warnings.append(f"{row['ck_key']} expirée à la date de référence")
            else:
                warnings.append(f"{row['ck_key']} contestée")
    when_block, when_warnings, when_limits = _when_not(payload.get("when_not_to_use"))
    warnings.extend(when_warnings)
    limitations.extend(when_limits)
    if when_block is not None and block is None:
        block = when_block
    used = [
        {
            "ck_key": row["ck_key"],
            "version": row["version"],
            "expires_on": row["expires_on"],
            "as_of": row["as_of"],
        }
        for row in parameters
    ]
    knowledge_ref = {
        "key": item["canonical_key"],
        "version": version["version_label"],
        "status_at_run": status,
    }
    revalidation_alerts = card.get("revalidation_alerts")
    if revalidation_alerts:
        knowledge_ref["revalidation_alerts"] = revalidation_alerts
    return {
        "knowledge_ref": knowledge_ref,
        "warnings": warnings,
        "limitations": limitations,
        "alternatives": alternatives,
        "assumptions": assumptions,
        "parameters_used": used or None,
        "block": block,
    }


def _other(relation: dict, item_id: str):
    if relation["from_item"] == item_id:
        return relation["to_item"]
    if relation["to_item"] == item_id:
        return relation["from_item"]
    return None


def _text_limits(version: dict) -> list:
    rows = []
    for field in ("limits", "uncertainties"):
        text = version.get(field)
        if text:
            rows.append(str(text))
    return rows


def _assumptions(payload: dict) -> list:
    rows = []
    for item in payload.get("testable_assumptions") or []:
        if isinstance(item, dict):
            text = item.get("text") or item.get("texte")
            if not text:
                raise AssetError(INPUT_INVALID, "hypothèse testable sans texte")
            rows.append({"text": str(text), "verified": False})
        else:
            rows.append({"text": str(item), "verified": False})
    return rows


def _when_not(entries):
    if not entries:
        return None, [], []
    if not isinstance(entries, list):
        raise AssetError(INPUT_INVALID, "when_not_to_use doit être une liste")
    warnings = []
    limitations = []
    block = None
    for item in entries:
        if isinstance(item, dict):
            text = item.get("text") or item.get("texte")
            gravity = item.get("gravity") or item.get("gravite")
            if not text:
                raise AssetError(INPUT_INVALID, "when_not_to_use sans texte")
            if gravity not in GRAVITY:
                raise AssetError(INPUT_INVALID, "gravité de piège inconnue")
            if gravity == "critique":
                block = AssetError(PRECONDITION_FAILED, str(text))
            elif gravity == "elevee":
                warnings.append(str(text))
            else:
                limitations.append(str(text))
        else:
            warnings.append(str(item))
    return block, warnings, limitations


def _alternative(knowledge: CoreKnowledge, other: dict, relation: dict) -> dict:
    version = knowledge.versions[other["current_version_id"]]
    payload = version.get("type_payload") or {}
    method_id = payload.get("method_id") or other["canonical_key"]
    return {
        "method_id": str(method_id),
        "reason": relation.get("note") or "alternative_to",
    }
