"""S10.6 — revue des spécifications. Annexe B, registre V-, écarts listés."""

import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SPECS = ROOT / "docs" / "specs"
REGISTRE = SPECS / "registre-v.json"
ECARTS = SPECS / "ecarts.json"

EXPECTED_V = (
    [f"V-{n:02d}" for n in range(1, 13)]
    + [f"V-LB-{n:02d}" for n in range(1, 13)]
    + [f"V-KN-{n:02d}" for n in range(1, 11)]
    + [f"V-GV-{n:02d}" for n in range(1, 10)]
    + [f"V-AR-{n:02d}" for n in range(1, 10)]
)
STATUSES = {"tranche", "traite", "partiel", "ouvert", "introuvable", "hors_clone"}
GUIDE_PARTS = (
    "00_guide_maitre_p0.md",
    "00_guide_maitre_p1.md",
    "00_guide_maitre_p2.md",
    "00_guide_maitre_p3.md",
    "00_guide_maitre_p4.md",
    "00_guide_maitre_p5.md",
    "00_guide_maitre_p6.md",
    "00_guide_maitre_p7.md",
    "00_guide_maitre_p8.md",
    "00_guide_maitre_p9.md",
    "00_guide_maitre_annexes.md",
)
WORD_COPIES = (
    "AQE_Catalogue_de_reference.md",
    "AQE_Reference_Catalog_EN.md",
    "AKB_Module1_Asset_Play_Reports.md",
    "AKB_Module2_Research_Library.md",
    "AKB_Module3_Core_Knowledge.md",
    "AKB_Module4_Governance_Indexing.md",
)


def test_annexe_b_guide_and_module_copies_exist():
    for name in GUIDE_PARTS + WORD_COPIES:
        path = SPECS / name
        assert path.is_file(), name
        assert path.stat().st_size > 0, name


def test_registry_covers_fifty_two_points_and_treats_each():
    payload = json.loads(REGISTRE.read_text(encoding="utf-8"))
    points = payload["points"]
    assert [item["id"] for item in points] == EXPECTED_V
    assert len(points) == 52
    for item in points:
        assert item["status"] in STATUSES, item["id"]
        assert item.get("where")
        assert item.get("blocks")
        if item["status"] in {"ouvert", "partiel", "introuvable"}:
            assert item.get("question"), item["id"]
        if item["status"] in {"tranche", "traite"}:
            assert item.get("source"), item["id"]


def test_every_code_spec_gap_is_listed():
    payload = json.loads(ECARTS.read_text(encoding="utf-8"))
    gaps = payload["gaps"]
    assert gaps
    ids = [item["id"] for item in gaps]
    assert len(ids) == len(set(ids))
    for item in gaps:
        assert item.get("spec")
        assert item.get("code")
        assert item.get("treatment") in {"documente", "code_aligne", "decision_humaine"}
