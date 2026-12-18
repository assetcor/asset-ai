"""Incidents Guide 7.7. Un critique arrête les écritures du journal. Compte rendu obligatoire."""

from __future__ import annotations

from asset_ia.clock import iso_utc
from asset_ia.contracts import load_json
from asset_ia.errors import INSUFFICIENT_DATA, INPUT_INVALID, PRECONDITION_FAILED, AssetError
from asset_ia.values import reject_floats


def catalog() -> dict:
    return load_json("incidents_7_7.v1.json")


def classify(kind: str) -> str:
    for row in catalog()["levels"]:
        if kind in row["kinds"]:
            return row["id"]
    raise AssetError(INPUT_INVALID, f"nature d'incident inconnue : {kind}")


def open_incident(gov, *, kind: str, cause: str, effect: str) -> dict:
    if not cause or not effect:
        raise AssetError(INPUT_INVALID, "cause et effet obligatoires")
    level = classify(kind)
    record = {
        "incident_id": f"inc-{len(gov.incidents) + 1:04d}",
        "kind": kind,
        "level": level,
        "status": "ouvert",
        "cause": cause,
        "effect": effect,
        "correction": None,
        "prevention": None,
        "opened_at": iso_utc(gov.clock.now()),
        "closed_at": None,
    }
    reject_floats(record, "incident")
    gov.incidents.append(record)
    if level == "critique":
        gov.writes_halted = True
        gov.journal.halt("incident critique Guide 7.7")
    return dict(record)


def close_incident(
    gov,
    incident_id: str,
    *,
    actor: str,
    correction: str,
    prevention: str = "",
) -> dict:
    if actor in {"surveillance", "aqe", "investigation"}:
        raise AssetError(PRECONDITION_FAILED, "un agent ne clôt pas un incident")
    if not correction or not prevention:
        raise AssetError(
            PRECONDITION_FAILED,
            "compte rendu critique : correction et prévention obligatoires",
        )
    for record in gov.incidents:
        if record["incident_id"] != incident_id:
            continue
        if record["status"] != "ouvert":
            raise AssetError(PRECONDITION_FAILED, "incident déjà clos")
        record["status"] = "clos"
        record["correction"] = correction
        record["prevention"] = prevention
        record["closed_at"] = iso_utc(gov.clock.now())
        record["closed_by"] = actor
        return dict(record)
    raise AssetError(PRECONDITION_FAILED, "incident inconnu")


def raise_occupancy_if_full(gov, *, used_bytes: int, cap_bytes: int):
    if cap_bytes < 1:
        raise AssetError(INSUFFICIENT_DATA, "plafond d'occupation absent (ADR-0013)")
    if used_bytes < cap_bytes:
        return None
    return open_incident(
        gov,
        kind="storage_occupancy",
        cause="usage mesuré atteint le plafond fourni",
        effect="plan saturé ; pas de purge automatique",
    )
