"""Identifiants canoniques. Formes officielles seulement, pas d'empreinte texte (étape 3)."""

from __future__ import annotations

import re
from typing import Dict, Optional

from asset_ia.errors import INPUT_INVALID, AssetError

ID_KEYS = ("doi", "arxiv", "nber", "ssrn", "openalex", "url")

_DOI_PREFIXES = (
    "https://doi.org/",
    "http://doi.org/",
    "https://dx.doi.org/",
    "http://dx.doi.org/",
)
_ARXIV_ABS = re.compile(
    r"^(?:https?://(?:www\.)?arxiv\.org/(?:abs|pdf)/)(.+?)(?:\.pdf)?$",
    re.IGNORECASE,
)
_ARXIV_VERSION = re.compile(r"v\d+$")
_NBER_DOI = re.compile(r"^10\.3386/(w\d+)$", re.IGNORECASE)
_NBER_URL = re.compile(
    r"nber\.org/papers/(w?\d+)",
    re.IGNORECASE,
)
_SSRN_DOI = re.compile(r"^10\.2139/ssrn\.(\d+)$", re.IGNORECASE)
_SSRN_URL = re.compile(r"ssrn\.com/abstract=(\d+)", re.IGNORECASE)
_OPENALEX = re.compile(r"(?:https?://openalex\.org/)?(W\d+)$", re.IGNORECASE)


def normalize_doi(value: str) -> str:
    text = value.strip()
    lowered = text.lower()
    for prefix in _DOI_PREFIXES:
        if lowered.startswith(prefix):
            text = text[len(prefix) :]
            break
    text = text.strip().lower()
    if not text.startswith("10."):
        raise AssetError(INPUT_INVALID, "DOI mal formé")
    return text


def normalize_arxiv(value: str) -> str:
    text = value.strip()
    match = _ARXIV_ABS.match(text)
    if match:
        text = match.group(1)
    text = text.strip()
    if text.lower().startswith("arxiv:"):
        text = text[6:]
    text = _ARXIV_VERSION.sub("", text)
    if not text:
        raise AssetError(INPUT_INVALID, "identifiant arXiv vide")
    return text


def arxiv_version_label(value: str) -> str:
    text = value.strip()
    match = _ARXIV_ABS.match(text)
    if match:
        text = match.group(1)
    version = re.search(r"(v\d+)$", text)
    return version.group(1) if version else "v1"


def normalize_openalex(value: str) -> str:
    match = _OPENALEX.search(value.strip())
    if not match:
        raise AssetError(INPUT_INVALID, "identifiant OpenAlex mal formé")
    return match.group(1).upper()


def nber_from_doi(doi: str) -> Optional[str]:
    match = _NBER_DOI.match(doi)
    return match.group(1).lower() if match else None


def nber_from_url(url: str) -> Optional[str]:
    match = _NBER_URL.search(url)
    if not match:
        return None
    raw = match.group(1).lower()
    return raw if raw.startswith("w") else f"w{raw}"


def ssrn_from_doi(doi: str) -> Optional[str]:
    match = _SSRN_DOI.match(doi)
    return match.group(1) if match else None


def ssrn_from_url(url: str) -> Optional[str]:
    match = _SSRN_URL.search(url)
    return match.group(1) if match else None


def arxiv_from_url(url: str) -> Optional[str]:
    if not url:
        return None
    if _ARXIV_ABS.match(url.strip()):
        return normalize_arxiv(url)
    return None


def empty_ids() -> Dict[str, str]:
    return {}


def add_id(ids: Dict[str, str], key: str, value: Optional[str]) -> None:
    if not value:
        return
    if key not in ID_KEYS:
        raise AssetError(INPUT_INVALID, f"clé d'identifiant inconnue : {key}")
    if key in ids and ids[key] != value:
        raise AssetError(INPUT_INVALID, f"deux valeurs pour {key}")
    ids[key] = value


def canonical_url(url: str) -> str:
    text = url.strip()
    if not (text.startswith("http://") or text.startswith("https://")):
        raise AssetError(INPUT_INVALID, "URL d'identifiant mal formée")
    return text
