#!/usr/bin/env python3
"""Compare deux millésimes CSV (fiche datée janv. 2025 – sept. 2026). JSON sur stdout."""

from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path

from asset_ia.contracts import validate
from asset_ia.errors import AssetError
from asset_ia.product.hicp_sd import pilot_dated_vintage_diffs


def _default_old(root: Path) -> tuple[Path, Path]:
    return (
        root / "sd/prc_hicp_minr__eurostat__2026-11-25.csv",
        root / "sd/prc_hicp_ctr__eurostat__2026-11-25.csv",
    )


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Tableau ancienne/nouvelle valeur (CSV Eurostat, pas de texte libre).",
    )
    parser.add_argument(
        "--old-rates",
        type=Path,
        help="prc_hicp_minr millésime actuel (défaut: sd/…2026-11-25.csv)",
    )
    parser.add_argument(
        "--old-contributions",
        type=Path,
        help="prc_hicp_ctr millésime actuel (défaut: sd/…2026-11-25.csv)",
    )
    parser.add_argument("--new-rates", type=Path, required=True)
    parser.add_argument("--new-contributions", type=Path, required=True)
    args = parser.parse_args()
    raw = os.environ.get("ASSET_IA_CORPUS_ROOT", "").strip()
    if not raw:
        print("ASSET_IA_CORPUS_ROOT requis", file=sys.stderr)
        return 2
    root = Path(raw)
    old_rates, old_ctr = _default_old(root)
    if args.old_rates is not None:
        old_rates = args.old_rates
    if args.old_contributions is not None:
        old_ctr = args.old_contributions
    for path in (old_rates, old_ctr, args.new_rates, args.new_contributions):
        if not path.is_file():
            print(f"fichier introuvable: {path}", file=sys.stderr)
            return 2
    try:
        diffs = pilot_dated_vintage_diffs(
            old_rates,
            old_ctr,
            args.new_rates,
            args.new_contributions,
        )
    except AssetError as error:
        print(f"{error.code}: {error.cause}", file=sys.stderr)
        return 1
    payload = {
        "canonical_key": "ck.inflation.ea_energy_aat_neig_services_2025_2026",
        "ancien": {
            "rates_path": str(old_rates),
            "contributions_path": str(old_ctr),
        },
        "nouveau": {
            "rates_path": str(args.new_rates),
            "contributions_path": str(args.new_contributions),
        },
        "diff_count": len(diffs),
        "diffs": diffs,
    }
    validate("pilot_dated_vintage_compare.v1.json", payload)
    json.dump(payload, sys.stdout, ensure_ascii=False, indent=2)
    sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())