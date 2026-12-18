"""Écriture distante des rapports. Clé de service uniquement, jamais journalisée."""

from __future__ import annotations

import json
import os
from typing import Optional
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

from asset_ia.errors import PRECONDITION_FAILED, AssetError


def _env(name: str) -> str:
    value = os.environ.get(name, "").strip()
    if not value:
        raise AssetError(PRECONDITION_FAILED, f"{name} manquant pour le dépôt distant")
    return value


def persist_remote(report: dict, render: Optional[dict] = None, source: str = "analytics_go") -> dict:
    url = _env("SUPABASE_URL").rstrip("/")
    key = _env("SUPABASE_SERVICE_KEY")
    body = {
        "p_report": report,
        "p_render_format": (render or {}).get("format") or "json",
        "p_render_content": (render or {}).get("content"),
        "p_source": source,
    }
    request = Request(
        f"{url}/rest/v1/rpc/ap_deposit_report",
        data=json.dumps(body).encode("utf-8"),
        headers={
            "apikey": key,
            "Authorization": f"Bearer {key}",
            "Content-Type": "application/json",
        },
        method="POST",
    )
    try:
        with urlopen(request, timeout=30) as response:
            payload = json.loads(response.read().decode("utf-8"))
    except HTTPError as error:
        raise AssetError(PRECONDITION_FAILED, f"dépôt distant refusé HTTP {error.code}") from error
    except URLError as error:
        raise AssetError(PRECONDITION_FAILED, "dépôt distant injoignable") from error
    if not isinstance(payload, dict) or not payload.get("report_id"):
        raise AssetError(PRECONDITION_FAILED, "dépôt distant sans report_id")
    return payload
