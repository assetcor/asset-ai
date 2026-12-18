"""Module 1 — rapports Asset Play. JSON source de vérité ; agrégats seulement."""

from asset_ia.akb.asset_play.aqe_bind import bind_report
from asset_ia.akb.asset_play.backlog import Backlog, results_lacking
from asset_ia.akb.asset_play.compare import compare_reports, reports_for_comparison
from asset_ia.akb.asset_play.entry import admit_play_snapshot, admit_report
from asset_ia.akb.asset_play.ingest import ingest_play_payload
from asset_ia.akb.asset_play.promotion import eligible_candidates, promotion_eligibility, propose_candidate
from asset_ia.akb.asset_play.render import render_html, render_text
from asset_ia.akb.asset_play.report import load_aai_v3, validate_report
from asset_ia.akb.asset_play.search import ResultIndex
from asset_ia.akb.asset_play.store import AssetPlayArchive, FileArchive

__all__ = [
    "AssetPlayArchive",
    "Backlog",
    "FileArchive",
    "bind_report",
    "results_lacking",
    "admit_play_snapshot",
    "admit_report",
    "compare_reports",
    "reports_for_comparison",
    "eligible_candidates",
    "ingest_play_payload",
    "promotion_eligibility",
    "propose_candidate",
    "render_html",
    "render_text",
    "ResultIndex",
    "load_aai_v3",
    "validate_report",
]
