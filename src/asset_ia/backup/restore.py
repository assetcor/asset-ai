"""Dump et restauration. Vérifier la chaîne du journal après rechargement (Guide 7.3)."""

from __future__ import annotations

import hashlib
from pathlib import Path

from asset_ia.akb.library.files import BlobStore
from asset_ia.clock import Clock
from asset_ia.errors import INPUT_INVALID, PRECONDITION_FAILED, AssetError
from asset_ia.governance.journal import EventLog
from asset_ia.log import FORBIDDEN_KEYS
from asset_ia.values import freeze, reject_floats

GUIDE_RECOVERY_ORDER = (
    "base",
    "politiques",
    "journal",
    "registres",
    "adaptateurs",
    "agents",
)
RECOVERY_ORDER = GUIDE_RECOVERY_ORDER[:4] + ("fichiers",) + GUIDE_RECOVERY_ORDER[4:]


def dump_journal(log: EventLog) -> dict:
    payload = {"events": log.events}
    reject_floats(payload, "backup_journal")
    _reject_secrets(payload)
    return freeze(payload)


def restore_journal(clock: Clock, payload: dict) -> EventLog:
    if not isinstance(payload, dict) or not isinstance(payload.get("events"), list):
        raise AssetError(INPUT_INVALID, "dump de journal illisible")
    _reject_secrets(payload)
    restored = EventLog(clock)
    restored._events = [dict(item) for item in payload["events"]]
    restored.verify()
    return restored


def dump_blobs(store: BlobStore) -> dict:
    files = []
    if store.root is None:
        items = store._memory.items()
        for name, data in items:
            files.append({"name": name, "sha256": hashlib.sha256(data).hexdigest()})
    else:
        for path in sorted(store.root.iterdir()):
            if not path.is_file():
                continue
            data = path.read_bytes()
            files.append({"name": path.name, "sha256": hashlib.sha256(data).hexdigest()})
    return {"files": files}


def restore_blobs(target: BlobStore, source: BlobStore, dump: dict) -> None:
    files = dump.get("files")
    if not isinstance(files, list):
        raise AssetError(INPUT_INVALID, "dump de fichiers illisible")
    for item in files:
        name = item["name"]
        expected = item["sha256"]
        data = _read_source(source, name)
        digest = hashlib.sha256(data).hexdigest()
        if digest != expected:
            raise AssetError(PRECONDITION_FAILED, "empreinte de fichier distincte du dump")
        suffix = Path(name).suffix or ""
        stem = Path(name).stem
        target.put(stem, data, suffix)


def _read_source(store: BlobStore, name: str) -> bytes:
    if store.root is None:
        data = store._memory.get(name)
        if data is None:
            raise AssetError(PRECONDITION_FAILED, "fichier absent de la mémoire source")
        return data
    path = store.root / name
    if not path.is_file():
        raise AssetError(PRECONDITION_FAILED, "fichier absent du dump source")
    return path.read_bytes()


def _reject_secrets(value: object) -> None:
    if isinstance(value, dict):
        for key, item in value.items():
            if str(key).lower() in FORBIDDEN_KEYS:
                raise AssetError(INPUT_INVALID, "un dump ne peut pas contenir de secret")
            _reject_secrets(item)
    elif isinstance(value, list):
        for item in value:
            _reject_secrets(item)
