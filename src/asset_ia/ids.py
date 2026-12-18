"""Identifiants. Module 4, section 3.1, et exemples de messages du guide (partie 6.2).

task- et msg- servent aux messages. Ils ne désignent pas un objet du registre.
Le module 4 ne donne pas encore de préfixe pour l'AQE ni pour Source Data.
"""

from __future__ import annotations

import re
import secrets
from datetime import datetime
from typing import Optional

from asset_ia.clock import ensure_utc
from asset_ia.errors import INPUT_INVALID, AssetError


_PATTERNS = (
    ("apc-", re.compile(r"^apc-[0-9]{8}-[0-9]{4,}$"), "asset_play"),
    ("aps-", re.compile(r"^aps-[0-9]{8}-[0-9]{4,}(?:-[a-z0-9]+)?$"), "asset_play"),
    ("apr-", re.compile(r"^apr-[a-z0-9]+-[0-9]{8}-v[0-9]+$"), "asset_play"),
    ("doc-", re.compile(r"^doc-[0-9]{4}-[0-9]{6}$"), "library"),
    ("int-", re.compile(r"^int-[0-9]{4}-[0-9]{4,}(?:-v[0-9]+)?$"), "library"),
    ("ck.", re.compile(r"^ck\.[a-z0-9_]+(?:\.[a-z0-9_]+)+$"), "knowledge"),
    ("run-", re.compile(r"^run-[0-9]{8}-[0-9]{4,8}$"), "governance"),
    ("man-", re.compile(r"^man-[0-9]{8}-[0-9]{4,8}$"), "governance"),
    ("fc-", re.compile(r"^fc-[0-9]{8}-[a-z0-9]+-[0-9]{4,}$"), "governance"),
    ("sdd-", re.compile(r"^sdd-[0-9]{8}-[0-9]{4,}$"), "source_data"),
    ("sds-", re.compile(r"^sds-[0-9]{8}-[0-9]{4,}$"), "source_data"),
    ("ipl-", re.compile(r"^ipl-[0-9]{8}-[0-9]{4,}$"), "library"),
    ("skill.", re.compile(r"^skill\.[a-z0-9_]+(?:\.[a-z0-9_]+)*$"), "governance"),
    ("task-", re.compile(r"^task-[0-9]{4,12}$"), None),
    ("msg-", re.compile(r"^msg-[0-9]{8}-[0-9]{6,8}$"), None),
)

HYPHEN_PREFIXES = tuple(prefix for prefix, _pattern, module in _PATTERNS if module is not None or prefix in {"task-", "msg-"})
GENERATED_PREFIXES = frozenset(
    {"apc-", "aps-", "apr-", "doc-", "int-", "run-", "man-", "fc-", "sdd-", "sds-", "ipl-", "task-", "msg-"}
)


def _digits(width: int) -> str:
    return f"{secrets.randbelow(10 ** width):0{width}d}"


def _moment(now: Optional[datetime]) -> datetime:
    if now is None:
        from datetime import timezone

        return datetime.now(timezone.utc)
    return ensure_utc(now)


def new_object_id(
    prefix: str,
    *,
    now: Optional[datetime] = None,
    slug: Optional[str] = None,
    version: Optional[int] = None,
) -> str:
    if prefix not in GENERATED_PREFIXES:
        raise AssetError(INPUT_INVALID, f"préfixe d'identifiant refusé : {prefix}")
    moment = _moment(now)
    day = moment.strftime("%Y%m%d")
    year = moment.strftime("%Y")
    if prefix == "doc-":
        return f"doc-{year}-{_digits(6)}"
    if prefix == "int-":
        base = f"int-{year}-{_digits(4)}"
        if version is None:
            return base
        _version(version)
        return f"{base}-v{version}"
    if prefix == "apr-":
        token = _slug(slug)
        number = 1 if version is None else _version(version)
        return f"apr-{token}-{day}-v{number}"
    if prefix == "fc-":
        return f"fc-{day}-{_slug(slug)}-{_digits(4)}"
    if prefix == "aps-" and slug is not None:
        return f"aps-{day}-{_digits(4)}-{_slug(slug)}"
    if prefix == "task-":
        return f"task-{day}{_digits(4)}"
    if prefix == "msg-":
        return f"msg-{day}-{_digits(6)}"
    widths = {"apc-": 4, "aps-": 4, "run-": 6, "man-": 4, "sdd-": 4, "sds-": 4, "ipl-": 4}
    return f"{prefix}{day}-{_digits(widths[prefix])}"


def require_id(value: str, expected_prefix: Optional[str] = None) -> str:
    if not isinstance(value, str):
        raise AssetError(INPUT_INVALID, "un identifiant doit être une chaîne")
    if expected_prefix is not None and not value.startswith(expected_prefix):
        raise AssetError(INPUT_INVALID, f"identifiant au mauvais préfixe : attendu {expected_prefix}")
    for prefix, pattern, _module in _PATTERNS:
        if value.startswith(prefix) and pattern.fullmatch(value):
            return value
    raise AssetError(INPUT_INVALID, f"identifiant refusé : {value}")


def module_of(value: str) -> Optional[str]:
    require_id(value)
    for prefix, pattern, module in _PATTERNS:
        if pattern.fullmatch(value):
            return module
    return None


def _slug(value: Optional[str]) -> str:
    if value is None or not re.fullmatch(r"[a-z0-9]+", value):
        raise AssetError(INPUT_INVALID, "suffixe d'identifiant refusé")
    return value


def _version(value: int) -> int:
    if isinstance(value, bool) or not isinstance(value, int) or value < 1:
        raise AssetError(INPUT_INVALID, "version d'identifiant refusée")
    return value
