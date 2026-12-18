"""Parcours D — archive du rapport hebdomadaire. Production et e-mail restent dans Play."""

from __future__ import annotations

from asset_ia.akb.asset_play.entry import admit_report
from asset_ia.akb.asset_play.mapper import reject_player_keys
from asset_ia.akb.asset_play.render import render_html, render_text
from asset_ia.akb.asset_play.report import load_aai_v3, validate_report
from asset_ia.akb.asset_play.store import AssetPlayArchive
from asset_ia.errors import PRECONDITION_FAILED, AssetError


def refuse_live_email(gov) -> None:
    gov.journal.append(
        actor="asset_play_pipeline",
        action="delivery.skipped",
        details={"reason": "envoi dans Play ; ADR-0015 ouvert dans Asset IA"},
    )
    raise AssetError(
        PRECONDITION_FAILED,
        "envoi e-mail hors de ce dépôt (Play / ADR-0015)",
    )


def run_weekly_archive(system, archive: AssetPlayArchive, report: dict | None = None) -> dict:
    """Étapes 1–12 côté AKB : battement, contrôles, rendu, archive, registre. Pas d'e-mail."""
    payload = report if report is not None else load_aai_v3()
    reject_player_keys(payload)
    validate_report(payload)
    beat = system.watch.beat(
        "weekly_play_report",
        items_processed=1,
        note="archive AAI v3 ; production dimanche dans Play",
    )
    html = render_html(payload)
    text = render_text(payload)
    admit_report(payload, html, archive=archive)
    admit_report(payload, text, archive=archive)
    stored = archive.deposit(payload)
    archive.store_render(stored["report_id"], {"format": "html", "content": html})
    archive.store_render(stored["report_id"], {"format": "texte", "content": text})
    gov = system.governance
    _register(gov, stored["snapshot"]["snapshot_id"], "ap_copy")
    _register(gov, stored["report_id"], "ap_report")
    if stored["snapshot"]["snapshot_id"] in gov.objects and stored["report_id"] in gov.objects:
        gov.add_relation(
            actor="orchestrator",
            from_id=stored["report_id"],
            to_id=stored["snapshot"]["snapshot_id"],
            relation="derived_from",
        )
    gov.journal.append(
        actor="asset_play_pipeline",
        action="delivery.skipped",
        details={"report_id": stored["report_id"], "reason": "Play envoie ; ADR-0015"},
        object_id=stored["report_id"],
    )
    return {
        "heartbeat": beat,
        "report_id": stored["report_id"],
        "snapshot_id": stored["snapshot"]["snapshot_id"],
        "hash": stored["hash"],
        "delivery": "skipped",
        "kind": stored["kind"],
    }


def _register(gov, object_id: str, object_type: str) -> None:
    if object_id in gov.objects:
        return
    gov.register_object(
        actor="asset_play_pipeline",
        object_id=object_id,
        object_type=object_type,
        data_class="interne",
        provenance={"author": "asset_play_pipeline"},
        version_label="1",
    )
