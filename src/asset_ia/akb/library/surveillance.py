"""Surveillance Library : rétractations, versions, état des sources. Pas d'envoi."""

from __future__ import annotations

from typing import List, Optional

from asset_ia.akb.library.store import ResearchLibrary
from asset_ia.errors import INPUT_INVALID, PRECONDITION_FAILED, AssetError

RETRACTION_UPDATES = frozenset({"correction", "retractation", "retrait_de_version"})
SKIP_REOPEN = frozenset({"en_cours", "revisee", "obsolete"})


def apply_retraction_alert(
    library: ResearchLibrary,
    *,
    actor: str,
    document_id: str,
    update_kind: str,
    alert_source: str,
    version_id: Optional[str] = None,
    note: Optional[str] = None,
) -> dict:
    if actor != "surveillance":
        raise AssetError(PRECONDITION_FAILED, "seule la surveillance émet une alerte de rétractation")
    if update_kind not in RETRACTION_UPDATES:
        raise AssetError(INPUT_INVALID, "nature de mise à jour inconnue")
    library.governance.get_source(alert_source)
    if document_id not in library.documents:
        raise AssetError(INPUT_INVALID, "document inconnu")
    if version_id is not None:
        version = library.versions.get(version_id)
        if version is None or version["document_id"] != document_id:
            raise AssetError(INPUT_INVALID, "version d'alerte inconnue")
    stored = library.documents[document_id]
    stored["retraction_status"] = update_kind
    reopened = _reopen_studies(library, actor=actor, document_id=document_id, version_id=version_id)
    alert = {
        "document_id": document_id,
        "update_kind": update_kind,
        "alert_source": alert_source,
        "version_id": version_id,
        "note": note,
        "reopened_study_ids": reopened,
    }
    library.alerts.append(alert)
    library.governance.journal.append(
        actor=actor,
        action="library.retraction.alert",
        object_id=document_id,
        details={
            "update_kind": update_kind,
            "alert_source": alert_source,
            "reopened": reopened,
        },
    )
    return dict(alert)


def report_source_health(
    library: ResearchLibrary,
    *,
    actor: str,
    source_id: str,
    health_status: str,
) -> dict:
    if actor != "surveillance":
        raise AssetError(PRECONDITION_FAILED, "santé de source Library : surveillance seulement")
    return library.governance.record_health(
        actor=actor,
        source_id=source_id,
        health_status=health_status,
    )


def source_states(library: ResearchLibrary) -> List[dict]:
    return [library.governance.get_source(source_id) for source_id in library.governance.sources]


def _reopen_studies(
    library: ResearchLibrary,
    *,
    actor: str,
    document_id: str,
    version_id: Optional[str],
) -> List[str]:
    reopened: List[str] = []
    for study in library.studies.values():
        if not _uses_document(study, document_id, version_id):
            continue
        current = study["validation_status"]
        if current in SKIP_REOPEN:
            continue
        study["validation_status"] = "revisee"
        library.governance.objects[study["study_id"]]["status"] = "revisee"
        library.governance.journal.append(
            actor=actor,
            action="library.study.reopen",
            object_id=study["study_id"],
            details={"from": current, "to": "revisee", "document_id": document_id},
        )
        reopened.append(study["study_id"])
    return reopened


def _uses_document(study: dict, document_id: str, version_id: Optional[str]) -> bool:
    for item in list(study.get("sources_used") or []) + list(study.get("evidence", {}).get("kept_documents") or []):
        if item.get("document_id") != document_id:
            continue
        if version_id is None or item.get("version_id") == version_id:
            return True
    return False
