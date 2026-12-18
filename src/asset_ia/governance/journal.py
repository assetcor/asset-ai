"""Journal append-only à empreintes chaînées. Module 4, section 13 et T-GV-02, T-GV-03."""

from __future__ import annotations

from typing import Optional

from asset_ia.clock import Clock, iso_utc
from asset_ia.errors import INPUT_INVALID, OUT_OF_DOMAIN, PRECONDITION_FAILED, AssetError
from asset_ia.governance.hashing import fingerprint
from asset_ia.ids import require_id
from asset_ia.log import FORBIDDEN_KEYS
from asset_ia.values import freeze, reject_floats

_BODY_FIELDS = ("occurred_at", "actor", "action", "object_id", "details", "prev_hash")


def _reject_secrets(value: object) -> None:
    if isinstance(value, dict):
        for key, item in value.items():
            if str(key).lower() in FORBIDDEN_KEYS:
                raise AssetError(INPUT_INVALID, "un journal ne peut pas contenir de secret")
            _reject_secrets(item)
    elif isinstance(value, list):
        for item in value:
            _reject_secrets(item)


class EventLog:
    def __init__(self, clock: Clock) -> None:
        self._clock = clock
        self._events = []
        self._halted = None

    def halt(self, reason: str) -> None:
        self._halted = reason or "écritures arrêtées"

    @property
    def events(self) -> list:
        return [dict(event) for event in self._events]

    def append(
        self,
        *,
        actor: str,
        action: str,
        object_id: Optional[str] = None,
        details: Optional[dict] = None,
    ) -> dict:
        if self._halted:
            raise AssetError(
                PRECONDITION_FAILED,
                f"écritures journal arrêtées ({self._halted})",
            )
        if not actor or not action:
            raise AssetError(INPUT_INVALID, "acteur et action sont obligatoires")
        if object_id is not None:
            require_id(object_id)
        payload = freeze(details or {})
        reject_floats(payload, "details")
        _reject_secrets(payload)
        previous = self._events[-1]["row_hash"] if self._events else ""
        body = {
            "occurred_at": iso_utc(self._clock.now()),
            "actor": actor,
            "action": action,
            "object_id": object_id,
            "details": payload,
            "prev_hash": previous,
        }
        try:
            digest = fingerprint(body)
        except TypeError as error:
            raise AssetError(INPUT_INVALID, "détail de journal non sérialisable") from error
        event = dict(body)
        event["event_id"] = len(self._events) + 1
        event["row_hash"] = digest
        self._events.append(event)
        return dict(event)

    def update(self, event_id: int, **_changes: object) -> None:
        raise AssetError(OUT_OF_DOMAIN, "journal immuable")

    def delete(self, event_id: int) -> None:
        raise AssetError(OUT_OF_DOMAIN, "journal immuable")

    def verify(self) -> None:
        previous = ""
        for event in self._events:
            if event["prev_hash"] != previous:
                raise AssetError(PRECONDITION_FAILED, "chaîne d'empreintes rompue")
            body = {field: event[field] for field in _BODY_FIELDS}
            if fingerprint(body) != event["row_hash"]:
                raise AssetError(PRECONDITION_FAILED, "empreinte incohérente")
            previous = event["row_hash"]
