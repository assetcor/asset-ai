"""Restitution. Chiffres uniquement depuis les enveloppes. T-KN-13, AP-32, AP-33."""

from __future__ import annotations

import re
from html import escape
from typing import Optional, Sequence

from asset_ia.contracts import validate
from asset_ia.errors import INPUT_INVALID, PRECONDITION_FAILED, AssetError
from asset_ia.response.cite import render_citations
from asset_ia.values import reject_floats

TEMPLATES = frozenset({"concept", "quantitative"})
_CLAIM_NUMBER = re.compile(r"-?\d+(?:[.,]\d+)?")


def render(
    knowledge,
    *,
    citations: Sequence[str],
    actor: str,
    template: str = "concept",
    envelopes: Optional[list] = None,
    claims: Optional[list] = None,
) -> dict:
    if template not in TEMPLATES:
        raise AssetError(INPUT_INVALID, "gabarit de restitution inconnu")
    cited = render_citations(knowledge, citations, actor=actor)
    packs = list(envelopes or [])
    if template == "quantitative" and not packs:
        raise AssetError(PRECONDITION_FAILED, "gabarit quantitatif : enveloppe AQE obligatoire")
    figures = [_figure(item) for item in packs]
    allowed = {item["value"] for item in figures}
    _refuse_external_numbers(claims, allowed)
    figure_blocks = []
    for item in figures:
        figure_blocks.append(
            "<section class=\"figure\">"
            f"<p>Chiffre issu de l'enveloppe <code>{escape(item['run_id'])}</code> "
            f"({escape(item['method_id'])} {escape(item['method_version'])}).</p>"
            f"<p><data class=\"figure\" data-run=\"{escape(item['run_id'])}\">"
            f"{escape(item['value'])}</data> {escape(item['unit'])}</p>"
            f"<p>Statut de confiance AQE : {escape(item['confidence'])} "
            "(axe distinct du statut de connaissance ; "
            "ne pas lire comme une confiance élevée au sens du rapport).</p>"
            "<p>Ce chiffre décrit le calcul de l'enveloppe, pas une loi générale.</p>"
            "</section>"
        )
    html = cited["html"].replace(
        "</body>",
        "".join(figure_blocks) + "</body>",
        1,
    )
    payload = {
        "citations": cited["citations"],
        "warnings": cited["warnings"],
        "html": html,
        "figures": figures,
        "template": template,
    }
    validate("response_render_result.v1.json", payload)
    return payload


def _figure(envelope: dict) -> dict:
    if not isinstance(envelope, dict):
        raise AssetError(INPUT_INVALID, "enveloppe illisible")
    reject_floats(envelope, "envelope")
    validate("result_envelope.v1.json", envelope)
    if "error" in envelope:
        raise AssetError(PRECONDITION_FAILED, "enveloppe en erreur : aucun chiffre à restituer")
    result = envelope.get("result") or {}
    value = result.get("value")
    unit = result.get("unit")
    if value in (None, "") or not unit:
        raise AssetError(PRECONDITION_FAILED, "enveloppe sans valeur ou sans unité")
    if not isinstance(value, str):
        raise AssetError(INPUT_INVALID, "valeur d'enveloppe hors chaîne décimale")
    confidence = (envelope.get("confidence_status") or {}).get("status") or "non_calculable"
    return {
        "run_id": envelope["run_id"],
        "method_id": envelope["method_id"],
        "method_version": envelope["method_version"],
        "value": value,
        "unit": unit,
        "confidence": confidence,
    }


def _refuse_external_numbers(claims: Optional[list], allowed: set) -> None:
    if not claims:
        return
    if not isinstance(claims, list):
        raise AssetError(INPUT_INVALID, "claims illisibles")
    for index, claim in enumerate(claims):
        if not isinstance(claim, str):
            raise AssetError(INPUT_INVALID, f"claims[{index}] illisible")
        for match in _CLAIM_NUMBER.finditer(claim):
            token = match.group(0).replace(",", ".")
            if token not in allowed:
                raise AssetError(
                    INPUT_INVALID,
                    "chiffre hors enveloppe AQE",
                )
