#!/usr/bin/env python3
"""Régénère l'écran déposé et les empreintes SCREEN_DIGESTS (post-mise à jour corpus / pins).

Usage interne agent : après changement RELEASE_PINS / horloge pilote, exécuter puis
recopier les digests affichés dans hicp_pilot.SCREEN_DIGESTS, corriger hicp_euro_area
séquentiel si besoin, mettre à jour pilot_review_journal.jsonl.
"""

from __future__ import annotations

import json
import os
import sys
from pathlib import Path

from asset_ia.akb.knowledge.review import packet_digest, review_packet
from asset_ia.product import hicp_pilot as hp
from asset_ia.product import pilot_review_journal as prj


def main() -> int:
    raw = os.environ.get("ASSET_IA_CORPUS_ROOT", "").strip()
    if not raw:
        print("ASSET_IA_CORPUS_ROOT requis", file=sys.stderr)
        return 2
    root = Path(raw)
    keys = list(hp.SCREEN_DIGESTS)
    old_verify = hp.verify_deposited_screen
    old_replay = prj.replay_pilot_review_journal
    hp.verify_deposited_screen = lambda *args, **kwargs: None
    prj.replay_pilot_review_journal = lambda *args, **kwargs: []
    try:
        status = hp.build_pilot_candidates(hp.pilot_governance(), corpus_root=root)
    finally:
        hp.verify_deposited_screen = old_verify
        prj.replay_pilot_review_journal = old_replay
    digests = {
        k: packet_digest(review_packet(status["knowledge"], k, actor="validation"))
        for k in keys
    }
    out = root / hp.SCREEN_PATH
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(status["review_html"], encoding="utf-8")
    print(json.dumps({"path": str(out), "pre_replay_digests": digests}, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())