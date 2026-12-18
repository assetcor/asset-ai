"""Message entre agents. Guide, parties 6.2 et 6.3.

Chaque type du catalogue a un schéma de payload versionné. Un message
invalide (type inconnu, corps hors schéma) est refusé avec INPUT_INVALID.
"""

from __future__ import annotations

from typing import Any, Optional

from asset_ia.contracts import contracts_dir, load_json, validate
from asset_ia.errors import INPUT_INVALID, AssetError
from asset_ia.ids import require_id
from asset_ia.values import reject_floats


def message_types() -> frozenset:
    return frozenset(load_json("message_types.v1.json")["types"])


def guide_6_3_types() -> frozenset:
    return frozenset(load_json("message_guide_63.v1.json")["guide_6_3"])


def catalog_extras() -> frozenset:
    return frozenset(
        item["type"] for item in load_json("message_guide_63.v1.json")["extras"]
    )


def payload_catalog() -> dict:
    return load_json("message_payloads.v1.json")["payloads"]


def payload_schema(message_type: str) -> str:
    entry = payload_catalog().get(message_type)
    if entry is None:
        raise AssetError(INPUT_INVALID, f"type de message sans schéma : {message_type}")
    return entry["schema"]


def assert_payload_catalog_aligned() -> None:
    types = message_types()
    payloads = payload_catalog()
    missing = sorted(types - set(payloads))
    extra = sorted(set(payloads) - types)
    if missing or extra:
        raise AssetError(
            INPUT_INVALID,
            f"catalogue de payloads désaligné : manquants={missing} extra={extra}",
        )
    expected = guide_6_3_types() | catalog_extras()
    if types != expected:
        raise AssetError(
            INPUT_INVALID,
            "catalogue distinct du guide 6.3 et des extras déclarés",
        )
    for kind, entry in payloads.items():
        if entry.get("schema_version") != "1":
            raise AssetError(INPUT_INVALID, f"schema_version manquante pour {kind}")
        path = contracts_dir() / entry["schema"]
        if not path.is_file():
            raise AssetError(INPUT_INVALID, f"schéma absent : {entry['schema']}")


def _refuse_digits_in_interpretation(message: dict) -> None:
    block = message.get("interpretation")
    if block is None:
        return
    text = block.get("text") if isinstance(block, dict) else None
    if isinstance(text, str) and any(char.isdigit() for char in text):
        raise AssetError(
            INPUT_INVALID,
            "chiffre en texte libre d'interprétation (Guide 6.2)",
        )


def accept(message: dict) -> dict:
    if not isinstance(message, dict):
        raise AssetError(INPUT_INVALID, "message illisible")
    reject_floats(message, "message")
    validate("message.v1.json", message)
    kind = message["message_type"]
    if kind not in message_types():
        raise AssetError(INPUT_INVALID, f"type de message inconnu : {kind}")
    payload = message.get("payload")
    if not isinstance(payload, dict):
        raise AssetError(INPUT_INVALID, "payload obligatoire")
    validate(payload_schema(kind), payload)
    _refuse_digits_in_interpretation(message)
    return message


def build_message(
    *,
    message_type: str,
    message_id: str,
    task_id: str,
    sent_at: str,
    sender: str,
    payload: dict,
    run_id: Optional[str] = None,
    interpretation: Optional[dict] = None,
) -> dict:
    if message_type not in message_types():
        raise AssetError(INPUT_INVALID, f"type de message inconnu : {message_type}")
    require_id(message_id, "msg-")
    require_id(task_id, "task-")
    if run_id is not None:
        require_id(run_id, "run-")
    if not sent_at.endswith("Z") and not sent_at.endswith("+00:00"):
        raise AssetError(INPUT_INVALID, "sent_at doit être en UTC")
    message: dict[str, Any] = {
        "message_type": message_type,
        "schema_version": "1",
        "message_id": message_id,
        "task_id": task_id,
        "sent_at": sent_at,
        "sender": sender,
        "payload": payload,
    }
    if run_id is not None:
        message["run_id"] = run_id
    if interpretation is not None:
        message["interpretation"] = interpretation
    return accept(message)


assert_payload_catalog_aligned()
