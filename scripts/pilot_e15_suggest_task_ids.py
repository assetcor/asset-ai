#!/usr/bin/env python3
"""Suggère six task_id valides pour review_step (préfixe numérique sans task-)."""

from __future__ import annotations

import argparse
import sys

from asset_ia.product.pilot_e15_prepare_decision import _bundle_task_id


def main() -> int:
    parser = argparse.ArgumentParser(description="Six task_id pour pilot_e15_review_step.sh")
    parser.add_argument(
        "prefix",
        nargs="?",
        default="2026121017",
        help="chiffres seuls, 8–10 digits recommandés (suffixe 01–06 ajouté)",
    )
    parser.add_argument(
        "--count",
        type=int,
        default=6,
        help="nombre d'identifiants (défaut 6)",
    )
    args = parser.parse_args()
    if args.count < 1 or args.count > 99:
        print("count hors plage", file=sys.stderr)
        return 2
    for index in range(1, args.count + 1):
        print(_bundle_task_id(args.prefix, index))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())