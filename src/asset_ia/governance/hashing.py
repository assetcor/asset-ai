"""Empreinte canonique du chaînage. Module 4, GV-01.

Le module impose une chaîne d'empreintes et ne nomme pas l'algorithme.
Le socle utilise SHA-256 sur un JSON trié, sans espace.
"""

from __future__ import annotations

import hashlib
import json


def fingerprint(payload: dict) -> str:
    encoded = json.dumps(payload, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(encoded.encode("utf-8")).hexdigest()
