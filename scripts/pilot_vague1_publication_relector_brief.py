#!/usr/bin/env python3
"""Brief Markdown relecteur KC (stdout), lecture seule."""

from __future__ import annotations

import os
import sys
from pathlib import Path

from asset_ia.errors import AssetError
from asset_ia.product.pilot_vague1_publication_packets import publication_packet_index_payload
from asset_ia.product.pilot_vague1_publication_preflight import publication_preflight_payload

_GUIDES = {
    "ck.inflation.biens_hors_energie_label": "vague1-revue-regles.md",
    "ck.inflation.classification_break": "vague1-revue-regles.md",
    "ck.inflation.contribution_to_hicp": "vague1-revue-contribution.md",
    "ck.inflation.cutoff_september_2026": "vague1-revue-regles.md",
    "ck.inflation.hicp_euro_area": "vague1-revue-definition.md",
    "ck.inflation.non_energy_components_label": "vague1-revue-regles.md",
}


def main() -> int:
    raw = os.environ.get("ASSET_IA_CORPUS_ROOT", "").strip()
    if not raw:
        print("ASSET_IA_CORPUS_ROOT requis", file=sys.stderr)
        return 2
    root = Path(raw)
    if not root.is_dir():
        print("corpus pilote illisible", file=sys.stderr)
        return 2
    try:
        pre = publication_preflight_payload(root)
        pkt = publication_packet_index_payload(root)
    except AssetError as error:
        print(f"{error.code}: {error.cause}", file=sys.stderr)
        return 1
    hashes = {r["canonical_key"]: r["e15_journal_packet_hash"] for r in pkt["six_fiches"]}
    lines = [
        "# Brief relecteur — vague 1 (généré, lecture seule)",
        "",
        f"- `ready_for_kc_publication_review`: **{pre['ready_for_kc_publication_review']}**",
        f"- `publishable`: **{pre['publishable']}**",
        f"- `dated_expires_on`: {pre.get('dated_expires_on')}",
        f"- Écran : `{pkt['screen_doc']}`",
        "",
        "| # | Clé | Statut | KC-06 | Guide | Empreinte journal E-15 |",
        "|---|-----|--------|-------|-------|-------------------------|",
    ]
    for row in pre["six_fiches"]:
        key = row["canonical_key"]
        guide = _GUIDES.get(key, "—")
        ph = hashes.get(key, "—")
        lines.append(
            f"| {row['order']} | `{key}` | {row['status']} | "
            f"{'oui' if row['kc06_ready'] else 'non'} | `{guide}` | `{ph}` |"
        )
    lines.extend(
        [
            "",
            "Checklist S5.2 complète par fiche ; `validated` = acteur humain KC uniquement.",
            "Réf. : `docs/produit/vague1-publication-operateur.md`",
        ]
    )
    sys.stdout.write("\n".join(lines) + "\n")
    return 0 if pre["ready_for_kc_publication_review"] and pkt["complete"] else 1


if __name__ == "__main__":
    raise SystemExit(main())