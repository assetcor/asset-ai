"""S9.5 — archive immuable du brouillon. Propose ; ne valide pas (GV-15)."""

from __future__ import annotations

from asset_ia.errors import PRECONDITION_FAILED, AssetError
from asset_ia.governance.hashing import fingerprint
from asset_ia.product.parcours_c import FICHE_KEY, GUIDE_QUESTION

REX_KEY = "ck.s95.draft_not_client"


def archive_draft(system, draft: dict, dossier: dict) -> dict:
    gov = system.governance
    study_id = draft["study_id"]
    if any(row.get("study_id") == study_id for row in gov.report_archives.values()):
        raise AssetError(PRECONDITION_FAILED, "brouillon déjà archivé (objet immuable)")
    html = dossier["html"]
    html_hash = fingerprint({"html": html})
    envelope = draft["envelope"]
    snapshot_id = envelope["inputs_used"][0]["object_id"]
    _propose_rex(system, study_id, system.library.studies[study_id]["version_label"])
    ids = [
        study_id,
        FICHE_KEY,
        REX_KEY,
        draft["plan_id"],
        envelope["run_id"],
        snapshot_id,
    ]
    manifest_id = gov.create_manifest(
        actor="orchestrator",
        task_id=draft["task_id"],
        as_of=gov.clock.now(),
        items=[_pin_from_registry(gov, object_id) for object_id in ids],
        models=[{"name": "regles_ecrites", "role": "classification"}],
        methods=[{"method_id": envelope["method_id"], "version": envelope["method_version"]}],
    )
    record = {
        "manifest_id": manifest_id,
        "study_id": study_id,
        "html": html,
        "html_hash": html_hash,
        "publication": "interne_brouillon",
        "question": GUIDE_QUESTION,
    }
    gov.report_archives[manifest_id] = record
    gov.journal.append(
        actor="orchestrator",
        action="report.archive",
        object_id=manifest_id,
        details={"study_id": study_id, "html_hash": html_hash, "publication": "interne_brouillon"},
    )
    return dict(record)


def replay(system, manifest_id: str) -> dict:
    record = system.governance.report_archives.get(manifest_id)
    if record is None:
        raise AssetError(PRECONDITION_FAILED, "archive inconnue")
    current = fingerprint({"html": record["html"]})
    if current != record["html_hash"]:
        raise AssetError(PRECONDITION_FAILED, "archive altérée (GV-15)")
    pinned = system.governance.reproduce(manifest_id)
    return {
        "manifest_id": manifest_id,
        "html_hash": record["html_hash"],
        "object_ids": [item["id"] for item in pinned],
        "publication": record["publication"],
    }


def _pin_from_registry(gov, object_id: str) -> dict:
    record = gov.objects.get(object_id)
    if record is None:
        raise AssetError(PRECONDITION_FAILED, "objet absent du manifeste")
    return {"id": object_id, "version": record["version_label"], "module": record["module"]}


def _propose_rex(system, study_id: str, study_version: str) -> None:
    if REX_KEY in system.knowledge.items:
        return
    created = system.knowledge.create_item(
        actor="investigation",
        canonical_key=REX_KEY,
        item_type="limite",
        nature="connaissance_reutilisable",
        title_fr="Un brouillon de parcours C n'est pas un rapport client",
        title_en="A parcours C draft is not a client report",
        statement=(
            "L'archive interne_brouillon du parcours C d'exemple n'est pas une publication "
            "livrée à un client. Validated reste une décision humaine."
        ),
        limits="Exemple du guide ; thème produit non tranché.",
    )
    system.knowledge.attach_evidence(
        created["canonical_key"],
        actor="investigation",
        evidence_kind="etude_interne",
        target_id=study_id,
        target_version=study_version,
        role="soutient",
    )
