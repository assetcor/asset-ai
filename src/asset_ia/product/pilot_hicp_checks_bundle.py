"""Build et parse du bundle pilot_hicp_checks (six blocs JSON)."""

from __future__ import annotations

import json
from pathlib import Path

from asset_ia.contracts import validate
from asset_ia.errors import PRECONDITION_FAILED, AssetError

_EXPECTED_BLOCKS = (
    "verify",
    "preflight",
    "e15_status",
    "human_actions",
    "e15_progress",
    "next_action",
)


def parse_pilot_hicp_checks_stdout(stdout: str) -> dict:
    decoder = json.JSONDecoder()
    remaining = stdout.lstrip()
    blocks: dict = {}
    if not remaining:
        raise AssetError(PRECONDITION_FAILED, "sortie checks vide")
    for name in _EXPECTED_BLOCKS:
        try:
            value, offset = decoder.raw_decode(remaining)
        except json.JSONDecodeError as error:
            raise AssetError(
                PRECONDITION_FAILED,
                f"JSON checks illisible ({name})",
            ) from error
        blocks[name] = value
        remaining = remaining[offset:].lstrip()
    if remaining:
        raise AssetError(PRECONDITION_FAILED, "octets en trop après les six JSON checks")
    _validate_blocks(blocks)
    return blocks


def _validate_blocks(blocks: dict) -> None:
    validate("pilot_screen_verify.v1.json", blocks["verify"])
    validate("pilot_preflight_public.v1.json", blocks["preflight"])
    validate("pilot_e15_status.v1.json", blocks["e15_status"])
    validate("pilot_e15_human_actions.v1.json", blocks["human_actions"])
    validate("pilot_e15_progress.v1.json", blocks["e15_progress"])
    validate("pilot_e15_next_action.v1.json", blocks["next_action"])


def screen_verify_from_public(public: dict) -> dict:
    payload = {
        "screen_digests_aligned": public["screen_digests_aligned"],
        "in_review_count": len(public["in_review"]),
        "publishable": public["publishable"],
        "review_journal_line_count": public["review_journal"]["line_count"],
    }
    validate("pilot_screen_verify.v1.json", payload)
    return payload


def build_pilot_hicp_checks_bundle(corpus_root: Path) -> dict:
    from asset_ia.product.pilot_e15_derived import e15_surfaces_from_public
    from asset_ia.product.pilot_preflight import preflight_public, strict_preflight_issues

    public = preflight_public(corpus_root)
    reason = strict_preflight_issues(public)
    if reason:
        raise AssetError(PRECONDITION_FAILED, reason)
    if not public["screen_digests_aligned"]:
        raise AssetError(PRECONDITION_FAILED, "empreintes différentes de l'écran déposé")
    blocks = {
        "verify": screen_verify_from_public(public),
        "preflight": public,
        **e15_surfaces_from_public(public),
    }
    _validate_blocks(blocks)
    validate("pilot_hicp_checks_bundle.v1.json", blocks)
    return blocks


def dump_pilot_hicp_checks_bundle(blocks: dict, stream) -> None:
    for name in _EXPECTED_BLOCKS:
        json.dump(blocks[name], stream, ensure_ascii=False, indent=2)
        stream.write("\n")