"""Relecture chiffres SD déposés vs transcription partielle et contrôle Ribe épinglé."""

from __future__ import annotations

import json
from pathlib import Path

from asset_ia.contracts import validate
from asset_ia.errors import PRECONDITION_FAILED, AssetError
from asset_ia.product.hicp_pilot import DATED_PRIMARY_RELEASE
from asset_ia.product.hicp_sd import contribution_differentials, transcription_gaps

_SD_PARTIAL = "sd/hicp_ea_2025-09_2026-09_PARTIEL.csv"
_SD_RATES = "sd/prc_hicp_minr__eurostat__2026-12-17.csv"
_SD_CTR = "sd/prc_hicp_ctr__eurostat__2026-12-17.csv"
_SD_INDEX = "sd/prc_hicp_minr_i15__eurostat__2026-11-25.csv"
_SD_WEIGHTS = "sd/prc_hicp_iw_2024_2026__eurostat__2026-11-25.csv"
_SD_CONTROLE = "sd/controle_differentiel_2026-11-25.json"


def reverify_deposited_sd(corpus_root: Path) -> dict:
    communique = corpus_root / DATED_PRIMARY_RELEASE
    paths = {
        "partial": corpus_root / _SD_PARTIAL,
        "rates": corpus_root / _SD_RATES,
        "ctr": corpus_root / _SD_CTR,
        "index": corpus_root / _SD_INDEX,
        "weights": corpus_root / _SD_WEIGHTS,
        "controle": corpus_root / _SD_CONTROLE,
    }
    for label, path in paths.items():
        if not path.is_file():
            raise AssetError(PRECONDITION_FAILED, f"fichier SD manquant : {label}")
    gaps = transcription_gaps(paths["partial"], paths["rates"], paths["ctr"])
    diff = contribution_differentials(paths["index"], paths["weights"], paths["ctr"])
    pinned = json.loads(paths["controle"].read_text(encoding="utf-8"))
    matches = diff["flagged"] == pinned["flagged"]
    payload = {
        "communique_primary_present": communique.is_file(),
        "transcription_gaps": gaps,
        "differential_flagged_count": len(diff["flagged"]),
        "differential_matches_pinned_controle": matches,
    }
    validate("pilot_hicp_sd_reverify.v1.json", payload)
    return payload