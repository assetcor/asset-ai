"""Vue KC-06 par fiche candidate / en revue (rebuild pilote, lecture seule)."""

from __future__ import annotations

from pathlib import Path

from asset_ia.contracts import validate
from asset_ia.product.hicp_pilot import DATED_KEY, build_pilot_candidates, pilot_governance


def kc06_coverage_payload(corpus_root: Path) -> dict:
    status = build_pilot_candidates(pilot_governance(), corpus_root=corpus_root)
    rows = []
    for row in status["coverage"]:
        rows.append(
            {
                "canonical_key": row["canonical_key"],
                "status": row["status"],
                "kc06_ready": row["kc06_ready"],
                "sources": row["sources"],
                "evidence_count": row["evidence_count"],
                "supporting_count": row["supporting_count"],
            }
        )
    dated_row = next((r for r in rows if r["canonical_key"] == DATED_KEY), None)
    payload = {
        "dated_canonical_key": DATED_KEY,
        "dated_kc06_ready": dated_row["kc06_ready"] if dated_row else False,
        "in_review": list(status["in_review"]),
        "rows": rows,
    }
    validate("pilot_kc06_coverage.v1.json", payload)
    return payload