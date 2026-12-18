"""Empreintes journal E-15 (dernier complements) pour les six fiches publication."""

from __future__ import annotations

import json
from pathlib import Path

from asset_ia.contracts import validate
from asset_ia.product.pilot_vague1_publication_preflight import VAGUE1_PUBLICATION_SIX_KEYS

JOURNAL_REL = Path("notes/pilot_review_journal.jsonl")
OPERATOR_DOC = "docs/produit/vague1-publication-operateur.md"


def latest_complements_packet_hashes(corpus_root: Path) -> dict[str, str]:
    journal = corpus_root / JOURNAL_REL
    if not journal.is_file():
        return {}
    by_key: dict[str, str] = {}
    for line in journal.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        row = json.loads(line)
        if row.get("decision") != "complements":
            continue
        item = row.get("item_id") or row.get("canonical_key")
        ph = row.get("packet_hash")
        if item and ph:
            by_key[str(item)] = str(ph)
    return by_key


def publication_packet_index_payload(corpus_root: Path) -> dict:
    hashes = latest_complements_packet_hashes(corpus_root)
    rows = []
    for order, key in enumerate(VAGUE1_PUBLICATION_SIX_KEYS, start=1):
        rows.append(
            {
                "order": order,
                "canonical_key": key,
                "e15_journal_packet_hash": hashes.get(key),
            }
        )
    missing = [r["canonical_key"] for r in rows if not r["e15_journal_packet_hash"]]
    payload = {
        "operator_doc": OPERATOR_DOC,
        "journal_path": str(JOURNAL_REL),
        "screen_doc": "notes/revue_file_empreintes_stables_2026-12-17.html",
        "complete": not missing,
        "missing_keys": missing,
        "six_fiches": rows,
    }
    validate("pilot_vague1_publication_packet_index.v1.json", payload)
    return payload