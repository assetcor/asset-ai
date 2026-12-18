"""Interface commune d'adaptateur. Guide S1.7 ; module 4, section 5.

Les limites et conditions se lisent dans le registre. Rien n'est codé en dur.
Un adaptateur ne stocke pas le document d'étude.
"""

from __future__ import annotations

from typing import Callable, Optional

from asset_ia.errors import PRECONDITION_FAILED, AssetError

Probe = Callable[[dict], dict]


class SourceAdapter:
    def __init__(self, source: dict, probe: Optional[Probe] = None) -> None:
        if not isinstance(source, dict) or not source.get("source_id"):
            raise AssetError(PRECONDITION_FAILED, "source absente du registre")
        self.source = source
        self.probe = probe

    def rate_policy(self) -> str:
        note = self.source.get("rate_limit_note")
        if not isinstance(note, str) or not note.strip():
            raise AssetError(PRECONDITION_FAILED, "limites d'API absentes du registre")
        return note

    def health(self) -> dict:
        self.rate_policy()
        if self.source.get("access_method") == "manuel":
            return {
                "source_id": self.source["source_id"],
                "health_status": "ok",
                "rate_limit_note": self.source["rate_limit_note"],
            }
        if self.probe is None:
            raise AssetError(PRECONDITION_FAILED, "sonde de santé non fournie")
        observed = self.probe(self.source)
        status = observed.get("health_status")
        if status not in {"ok", "degrade", "en_panne"}:
            raise AssetError(PRECONDITION_FAILED, "sonde sans état de santé")
        return {
            "source_id": self.source["source_id"],
            "health_status": status,
            "rate_limit_note": self.source["rate_limit_note"],
        }
