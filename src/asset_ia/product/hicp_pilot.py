"""État du pilote IPCH. Candidate seulement. Aucune date inventée."""

from __future__ import annotations

import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Optional

from asset_ia.aqe.engine import Engine
from asset_ia.clock import Clock
from asset_ia.aqe.golden import run_declared, verify_pinned_file
from asset_ia.akb.knowledge.retrieve import get_item, search_items
from asset_ia.akb.knowledge.metrics import snapshot as knowledge_snapshot
from asset_ia.akb.knowledge.review import packet_digest, render_review_html, review_packet, review_queue
from asset_ia.akb.knowledge.store import SUPPORTING_ROLES, CoreKnowledge
from asset_ia.akb.library.catalog import register_institutional_sources
from asset_ia.akb.library.store import ResearchLibrary
from asset_ia.errors import INSUFFICIENT_DATA, PRECONDITION_FAILED, AssetError
from asset_ia.governance import Governance
from asset_ia.source_data.store import SourceData
from asset_ia.product.dated_parametre import load_dated_parametre_decision
from asset_ia.product.hicp_glossary import register_glossary
from asset_ia.product.hicp_import import (
    DIFFERENTIAL,
    METHOD,
    import_candidates,
    THEME_ONLY,
    knowledge_payloads,
    load_theme_rules,
    theme_only_status,
)
from asset_ia.product.hicp_manual import add_annual_contribution_passage, ingest_manual
from asset_ia.product.hicp_release import (
    ADDITIVITY_SECTION,
    ADDITIVITY_SENTENCE,
    COMPOSITION_SECTION,
    COMPOSITION_SENTENCE,
    EA21_SENTENCE,
    EFFECTED_SECTION,
    EFFECTED_SENTENCE,
    EXCLUDING_ENERGY_LABEL,
    EXCLUDING_ENERGY_SECTION,
    FLASH_SCHEDULE_SECTION,
    FLASH_SCHEDULE_SENTENCE,
    REVISION_SECTION,
    REVISION_SENTENCE,
    SECTION,
    SENTENCE,
    register_release_excerpts,
)

DATED_KEY = "ck.inflation.ea_energy_aat_neig_services_2025_2026"
PILOT_DEPOSITED_IN_REVIEW_COUNT = 6  # écran déposé 2026-11-25, journal vide
RELEASE_PINS = (
    {
        "path": "documents/eurostat/euro_indicators_2026-11-18.html",
        "hash": "3a0972e00f20ff3fe0a20d5fdc6b9a7b8003be30ab234bf273e273c21a47b072",
        "also_required": (EA21_SENTENCE,),
        "excerpts": (
            (EXCLUDING_ENERGY_LABEL, EXCLUDING_ENERGY_SECTION),
            (COMPOSITION_SENTENCE, COMPOSITION_SECTION),
            (ADDITIVITY_SENTENCE, ADDITIVITY_SECTION),
            (REVISION_SENTENCE, REVISION_SECTION),
        ),
        "targets": (
            (
                ("ck.inflation.non_energy_components_label", "contexte"),
                ("ck.inflation.biens_hors_energie_label", "contexte"),
            ),
            (("ck.inflation.hicp_euro_area", "contexte"),),
            (("ck.inflation.contribution_to_hicp", "contexte"),),
            (("ck.inflation.contribution_to_hicp", "contexte"),),
        ),
    },
    {
        "path": "documents/eurostat/releases/2-17122026-ap.html",
        "hash": "98c467584260979c0c3bd0e1ea19ade6f3db809e79f911df2864cad49452d4f2",
        "also_required": (EA21_SENTENCE,),
        "excerpts": ((COMPOSITION_SENTENCE, COMPOSITION_SECTION),),
        "targets": (((DATED_KEY, "contexte"),),),
    },
    {
        "path": "documents/eurostat/euro_indicators_2026-10-16.html",
        "hash": "bc583e495d92d29cf8b46e03f97d63b452975ca1095b96cffad0d423c3baf156",
        "excerpts": ((FLASH_SCHEDULE_SENTENCE, FLASH_SCHEDULE_SECTION),),
        "targets": ((("ck.inflation.cutoff_september_2026", "contexte"),),),
    },
    {
        "path": "documents/eurostat/releases/2-17122025-ap.html",
        "hash": "f7710a93bd368ea005ccdd010595d90b6b15b87fc9fa175b3565271dd02db912",
        "excerpts": ((SENTENCE, SECTION),),
        "targets": ((("ck.inflation.classification_break", "contexte"),),),
    },
    {
        "path": "documents/eurostat/releases/2-25022026-ap.html",
        "hash": "44b027aedf1ae6b468b486127a279c95251dbf24439c142fa5e45c81bd20e662",
        "excerpts": ((EFFECTED_SENTENCE, EFFECTED_SECTION),),
        "targets": ((("ck.inflation.classification_break", "contexte"),),),
    },
    {
        "path": "documents/eurostat/releases/2-18032026-ap.html",
        "hash": "d43e739b2bfdbc6ffa07007279d5e6054fb235a758646b424284d4c4bc5134bf",
        "excerpts": ((EFFECTED_SENTENCE, EFFECTED_SECTION),),
        "targets": ((("ck.inflation.classification_break", "contexte"),),),
    },
)
SNAPSHOT_PINS = (
    {
        "path": "sd/ingest_2026-11-25.json",
        "hash": "1fbbbfd066b2d3958d21a23d3803c276c81c2d43e86f68637e7081d75b6ee92f",
        "count": 14,
    },
    {
        "path": "sd/ingest_i15_2026-11-25.json",
        "hash": "e2c30e5561c0f30de044e6e8db16a391198d3b9d25634b67003b66dffde6fc73",
        "count": 5,
    },
)
SNAPSHOT_LINKS = (
    ("prc_hicp_minr/M/I15/", "ck.inflation.contribution_to_hicp", "calcul"),
    ("prc_hicp_minr/M/RCH_A/", "ck.inflation.hicp_euro_area", "contexte"),
    ("prc_hicp_ctr/", "ck.inflation.contribution_to_hicp", "calcul"),
    ("prc_hicp_iw/", "ck.inflation.contribution_to_hicp", "calcul"),
)
DATED_SNAPSHOT_LINKS = (
    ("prc_hicp_minr/M/RCH_A/", "contexte"),
    ("prc_hicp_ctr/", "soutient"),
)
DATED_PRIMARY_RELEASE = "documents/eurostat/releases/2-17122026-ap.html"
DOCUMENT_PINS = (
    {
        "pdf": "documents/eurostat/KS-GQ-24-003-EN-N.pdf",
        "pdf_hash": "81b542e433905c10a5c49f7aa94edb2628078d6e3a8438b76d23b0e5746a0bee",
        "page": "documents/eurostat/KS-GQ-24-003_2026-11-25.html",
        "page_hash": "71080cdcde1fad1fedeeb94b959391be9be7ff677c56938fe0f9a88b98927d92",
        "glossary": "documents/ecb/glossary_hicp_2026-11-25.html",
        "glossary_hash": "a7fbbadb64833ae523777012a24c087e6d95c556567bbeac4e1ebc84a4bb317d",
    },
)
SCREEN_PATH = "notes/revue_file_empreintes_stables_2026-12-17.html"
SCREEN_DIGESTS = {
    "ck.inflation.biens_hors_energie_label": "4264938a108b1ca47fda186f666499366ceb6248c76299b893bf58708078a7c0",
    "ck.inflation.classification_break": "51fa729e7d310fecf7a4347a70cb73918494bc709702198942d2fb82701b8c27",
    "ck.inflation.cutoff_september_2026": "8b467086b9934beb763d2fd812d349511777fe44c2b48c4b21bcfda4a8ed5e46",
    "ck.inflation.non_energy_components_label": "90f16e88f6e56f294271ca0e47385fdc5b5d80e2be540b6717e459dc8052e709",
    "ck.inflation.contribution_to_hicp": "ebc428b0b32f2eeeb5a22f86d712f55d05d8ab103cfd3990d6bd9dd72109563c",
    "ck.inflation.hicp_euro_area": "273f58921874fce5b26a17591f18e2815a7897048e8667a7afc8fdf41827e73a",
    "ck.inflation.no_causality": "7fb079b58ca644e59032606e317d8fb98fc0bee40105960e5d8f07028214707e",
    "ck.inflation.no_recommendation": "5595e3d3a82f9b30c6540099196d3145693e50dc42a866a4927f93df1cb77e3c",
}

_PILOT_BASE_COLLECTED = datetime(2026, 11, 25, 9, 0, tzinfo=timezone.utc)


def pilot_collected_at() -> datetime:
    decision = load_dated_parametre_decision()
    if decision is None:
        return _PILOT_BASE_COLLECTED
    recorded = decision.get("recorded_at")
    if not recorded:
        return _PILOT_BASE_COLLECTED
    instant = datetime.fromisoformat(str(recorded))
    if instant.tzinfo is None:
        instant = instant.replace(tzinfo=timezone.utc)
    return max(_PILOT_BASE_COLLECTED, instant)


def pilot_governance() -> Governance:
    return Governance(Clock(pilot_collected_at()))


def build_pilot_candidates(
    governance: Governance,
    *,
    corpus_root: Optional[Path] = None,
) -> dict:
    knowledge = CoreKnowledge(governance)
    if corpus_root is not None:
        knowledge.corpus_root = Path(corpus_root)
    theme = import_candidates(knowledge, load_theme_rules())
    core = import_candidates(knowledge, knowledge_payloads())
    blocked = list(theme["blocked"]) + list(core["blocked"])
    dated_decision = load_dated_parametre_decision()
    if dated_decision is None:
        if not any(row["canonical_key"] == DATED_KEY for row in blocked):
            raise AssetError(PRECONDITION_FAILED, "la fiche datée devrait rester bloquée")
        if DATED_KEY in knowledge.items:
            raise AssetError(PRECONDITION_FAILED, "la fiche datée est entrée au registre")
    else:
        dated_blocked = [row for row in blocked if row["canonical_key"] == DATED_KEY]
        if dated_blocked:
            raise AssetError(PRECONDITION_FAILED, "la fiche datée devrait être importée")
        if DATED_KEY not in knowledge.items:
            raise AssetError(PRECONDITION_FAILED, "la fiche datée absente du registre")
        if knowledge.items[DATED_KEY]["status"] != "candidate":
            raise AssetError(PRECONDITION_FAILED, "la fiche datée hors candidate")
    theme_only = theme_only_status(knowledge)
    differential = None
    linked = []
    dated = []
    restored = []
    documents = []
    knowledge.attach_evidence(
        "ck.inflation.contribution_to_hicp",
        actor="investigation",
        evidence_kind="methode_aqe",
        target_id=METHOD.method_id,
        target_version=METHOD.method_version,
        role="calcul",
    )
    report = run_declared(
        Engine(governance, knowledge=knowledge),
        knowledge,
        "ck.inflation.contribution_to_hicp",
    )
    if not report or any(not row["passed"] for row in report):
        raise AssetError(PRECONDITION_FAILED, "le cas de référence de la méthode échoue")
    golden = {"method_id": METHOD.method_id, "passed": True, "cases": len(report)}
    if corpus_root is not None:
        root = Path(corpus_root)
        differential = {
            "path": DIFFERENTIAL["path"],
            "hash": verify_pinned_file(DIFFERENTIAL, root),
        }
        if RELEASE_PINS or SNAPSHOT_PINS or DOCUMENT_PINS:
            register_institutional_sources(governance)
        library = None
        if RELEASE_PINS or DOCUMENT_PINS:
            library = ResearchLibrary(governance)
            knowledge.library = library
        dated = []
        if RELEASE_PINS:
            linked, dated = attach_pinned_releases(library, knowledge, root, RELEASE_PINS)
        if DOCUMENT_PINS:
            documents = attach_pinned_documents(library, knowledge, root, DOCUMENT_PINS)
        if SNAPSHOT_PINS:
            source = SourceData(governance)
            knowledge.source_data = source
            restored = attach_pinned_snapshots(source, knowledge, root, SNAPSHOT_PINS)
    theme_only = theme_only_status(knowledge)
    coverage = evidence_coverage(knowledge)
    if (
        dated_decision is not None
        and RELEASE_PINS
        and SNAPSHOT_PINS
        and DOCUMENT_PINS
    ):
        dated_row = next(
            (row for row in coverage if row["canonical_key"] == DATED_KEY),
            None,
        )
        if dated_row is None or not dated_row["kc06_ready"]:
            raise AssetError(
                PRECONDITION_FAILED,
                "fiche datée sans source primaire datée",
            )
    if RELEASE_PINS and SNAPSHOT_PINS and DOCUMENT_PINS:
        missing = [
            row["canonical_key"]
            for row in coverage
            if row["canonical_key"] not in THEME_ONLY and row["evidence_count"] == 0
        ]
        if missing:
            raise AssetError(PRECONDITION_FAILED, "fiche sans preuve déposée")
    relations = link_pilot_relations(knowledge)
    in_review = queue_ready_reviews(knowledge, coverage)
    for row in coverage:
        row["status"] = knowledge.items[row["canonical_key"]]["status"]
    candidates = sorted(
        key for key, item in knowledge.items.items() if item["status"] == "candidate"
    )
    served = unvalidated_served(knowledge)
    calculation = rerun_while_in_review(governance, knowledge)
    notes = _review_notes(calculation)
    for key, text in notes.items():
        knowledge.items[key]["review_note"] = text
    review_excludes = frozenset({DATED_KEY}) if dated_decision is not None else None
    review_html = render_review_html(
        knowledge,
        actor="validation",
        notes=notes,
        exclude_canonical_keys=review_excludes,
    )
    if " checked" in review_html:
        raise AssetError(PRECONDITION_FAILED, "écran de revue déjà statué")
    if dated_decision is None and DATED_KEY in review_html:
        raise AssetError(PRECONDITION_FAILED, "écran de revue déjà statué")
    for key in in_review:
        if key not in review_html:
            raise AssetError(PRECONDITION_FAILED, "fiche en revue absente de l'écran")
    review_order = _review_order(knowledge)
    digest_keys = (
        list(SCREEN_DIGESTS)
        if SCREEN_DIGESTS
        else [key for key in review_order if key != DATED_KEY]
    )
    pre_replay_digests = {
        key: packet_digest(review_packet(knowledge, key, actor="validation"))
        for key in digest_keys
    }
    if corpus_root is not None:
        from asset_ia.product.pilot_review_journal import journal_path, replay_pilot_review_journal

        replay_pilot_review_journal(
            knowledge,
            journal_path(Path(corpus_root)),
            review_digests=pre_replay_digests,
        )
        from asset_ia.product.pilot_kc_validation_journal import (
            journal_path as kc_validation_journal_path,
            replay_pilot_kc_validation_journal,
        )

        replay_pilot_kc_validation_journal(
            knowledge,
            kc_validation_journal_path(Path(corpus_root)),
            review_digests=pre_replay_digests,
        )
        for row in coverage:
            row["status"] = knowledge.items[row["canonical_key"]]["status"]
        candidates = sorted(
            key for key, item in knowledge.items.items() if item["status"] == "candidate"
        )
    fiches_validated = sorted(
        key for key, item in knowledge.items.items() if item["status"] == "validated"
    )
    in_review = sorted(
        key
        for key, item in knowledge.items.items()
        if item["status"] == "under_review"
    )
    review_digests = {
        key: packet_digest(review_packet(knowledge, key, actor="validation"))
        for key in digest_keys
    }
    review_packets = pilot_review_index(knowledge)
    review_html = _with_blocked_notice(review_html, blocked)
    if corpus_root is not None and RELEASE_PINS and SNAPSHOT_PINS and DOCUMENT_PINS:
        verify_deposited_screen(
            Path(corpus_root), review_digests, active_keys=in_review
        )
    metrics = knowledge_snapshot(knowledge)
    return {
        "candidates": candidates,
        "in_review": in_review,
        "blocked": blocked,
        "knowledge_metrics": metrics,
        "theme_only": theme_only["theme_only"],
        "coverage": coverage,
        "differential": differential,
        "golden": golden,
        "passages_linked": len(linked),
        "dated_documents_linked": len(dated),
        "snapshots_linked": len(restored),
        "documents_linked": len(documents),
        "fiches_validated": fiches_validated,
        "review_html": review_html,
        "served_as_validated": served,
        "calculation": calculation,
        "relations_linked": len(relations),
        "review_order": review_order,
        "review_digests": review_digests,
        "review_packets": review_packets,
        "publishable": False,
        "october_2026": "exclu",
        "knowledge": knowledge,
    }


def evidence_coverage(knowledge) -> list:
    rows = []
    for key in sorted(knowledge.items):
        item = knowledge.items[key]
        if item["status"] not in {"candidate", "under_review"}:
            raise AssetError(PRECONDITION_FAILED, "fiche hors candidate")
        links = [row for row in knowledge.evidence.values() if row["item_id"] == key]
        supporting = [row for row in links if row["role"] in SUPPORTING_ROLES]
        sources = sorted({row["source_id"] for row in supporting if row.get("source_id")})
        try:
            knowledge._require_sources(item)
            ready = True
        except AssetError as error:
            if error.code != INSUFFICIENT_DATA:
                raise
            ready = False
        rows.append(
            {
                "canonical_key": key,
                "status": item["status"],
                "evidence_count": len(links),
                "supporting_count": len(supporting),
                "sources": sources,
                "kc06_ready": ready,
            }
        )
    return rows


def verify_deposited_screen(
    root: Path, digests: dict, *, active_keys: list[str] | None = None
) -> None:
    path = root / SCREEN_PATH
    if not path.is_file():
        raise AssetError(PRECONDITION_FAILED, "écran de revue déposé introuvable")
    html = path.read_text(encoding="utf-8")
    if " checked" in html or DATED_KEY in html:
        raise AssetError(PRECONDITION_FAILED, "écran de revue déposé déjà statué")
    if html.count('type="checkbox">') != 56:
        raise AssetError(PRECONDITION_FAILED, "écran de revue déposé incomplet")
    if active_keys is not None:
        for key in active_keys:
            expected = SCREEN_DIGESTS.get(key)
            if expected is None:
                continue
            actual = digests.get(key)
            if actual != expected:
                raise AssetError(
                    PRECONDITION_FAILED,
                    "empreinte de paquet différente de l'écran déposé",
                )
    elif digests != SCREEN_DIGESTS:
        raise AssetError(PRECONDITION_FAILED, "empreinte de paquet différente de l'écran déposé")
    for digest in SCREEN_DIGESTS.values():
        if digest not in html:
            raise AssetError(PRECONDITION_FAILED, "empreinte absente de l'écran déposé")


def active_screen_digests_aligned(status: dict) -> bool:
    """True si chaque fiche encore under_review correspond à l'écran déposé."""
    in_review = frozenset(status.get("in_review") or [])
    digests = status.get("review_digests") or {}
    if not in_review:
        return True
    for key in in_review:
        expected = SCREEN_DIGESTS.get(key)
        if expected is None:
            continue
        if digests.get(key) != expected:
            return False
    return True


def _with_blocked_notice(html: str, blocked: list) -> str:
    if not blocked:
        return html
    if len(blocked) != 1 or blocked[0].get("block") != "expires_on absent":
        raise AssetError(PRECONDITION_FAILED, "le blocage de la fiche datée a changé")
    if blocked[0].get("canonical_key") != DATED_KEY:
        raise AssetError(PRECONDITION_FAILED, "le blocage de la fiche datée a changé")
    notice = "<p>Hors file : une fiche parametre_date, expires_on absent.</p>\n"
    if DATED_KEY in notice or any(character.isdigit() for character in notice):
        raise AssetError(PRECONDITION_FAILED, "un chiffre est entré dans l'écran de revue")
    if "</body>" not in html:
        raise AssetError(PRECONDITION_FAILED, "écran de revue illisible")
    return html.replace("</body>", notice + "</body>", 1)


def _review_order(knowledge) -> list:
    order = [row["canonical_key"] for row in review_queue(knowledge, actor="validation")]
    seen_candidate = False
    for key in order:
        status = knowledge.items[key]["status"]
        if status == "candidate":
            seen_candidate = True
        elif status == "under_review" and seen_candidate:
            raise AssetError(PRECONDITION_FAILED, "une fiche en revue est après une candidate")
        elif status not in {"under_review", "candidate"}:
            raise AssetError(PRECONDITION_FAILED, "fiche hors file de revue")
    return order


def _pilot_screen_digest_keys(knowledge) -> list[str]:
    if SCREEN_DIGESTS:
        return list(SCREEN_DIGESTS)
    screen_keys = frozenset(SCREEN_DIGESTS)
    keys = [
        key
        for key in _review_order(knowledge)
        if key != DATED_KEY and (not screen_keys or key in screen_keys)
    ]
    if screen_keys and set(keys) == set(screen_keys):
        return list(SCREEN_DIGESTS)
    return keys


def current_review_digests(knowledge) -> dict:
    return {
        key: packet_digest(review_packet(knowledge, key, actor="validation"))
        for key in _pilot_screen_digest_keys(knowledge)
    }


def pilot_review_index(knowledge) -> list:
    rows = []
    for key, digest in current_review_digests(knowledge).items():
        item = knowledge.items[key]
        screen = SCREEN_DIGESTS.get(key)
        rows.append(
            {
                "canonical_key": key,
                "status": item["status"],
                "packet_hash": digest,
                "screen_digest": screen,
                "aligned_with_screen": screen == digest if screen is not None else None,
            }
        )
    return rows


def pilot_review_decision_payload(
    knowledge,
    canonical_key: str,
    *,
    decision: str,
    checklist: dict,
    actor: str = "validation",
    require_screen_digest: bool = True,
) -> dict:
    from asset_ia.contracts import validate

    validate("pilot_review_checklist.v1.json", checklist)
    if canonical_key not in knowledge.items:
        raise AssetError(PRECONDITION_FAILED, "fiche absente du registre")
    digest = packet_digest(review_packet(knowledge, canonical_key, actor=actor))
    if require_screen_digest and canonical_key in SCREEN_DIGESTS:
        if digest != SCREEN_DIGESTS[canonical_key]:
            raise AssetError(PRECONDITION_FAILED, "empreinte différente de l'écran déposé")
    payload = {
        "item_id": canonical_key,
        "decision": decision,
        "checklist": checklist,
        "packet_hash": digest,
    }
    validate("knowledge_review_decision.v1.json", payload)
    return payload


def pilot_review_decision_from_corpus(
    corpus_root: Path,
    *,
    item_id: str,
    decision: str,
    task_id: str,
    checklist: dict,
) -> dict:
    from asset_ia.contracts import validate

    from asset_ia.product.pilot_review_journal import ALLOWED_DECISIONS, PILOT_HUMAN_DECISIONS

    if decision not in ALLOWED_DECISIONS:
        raise AssetError(PRECONDITION_FAILED, "décision inconnue")
    if decision not in PILOT_HUMAN_DECISIONS:
        raise AssetError(
            PRECONDITION_FAILED,
            "validation pilote interdite dans ce périmètre",
        )
    validate("pilot_review_checklist.v1.json", checklist)
    status = build_pilot_candidates(pilot_governance(), corpus_root=corpus_root)
    knowledge = status["knowledge"]
    if item_id not in knowledge.items:
        raise AssetError(PRECONDITION_FAILED, "fiche absente du registre")
    if knowledge.items[item_id]["status"] != "under_review":
        raise AssetError(PRECONDITION_FAILED, "fiche hors revue active")
    return pilot_review_decision_message(
        knowledge,
        task_id=task_id,
        canonical_key=item_id,
        decision=decision,
        checklist=checklist,
    )


def pilot_kc_validation_apply(
    knowledge,
    item_id: str,
    *,
    checklist: dict,
    packet_hash: str,
    actor: str = "validation",
) -> None:
    """Pose `validated` sur empreinte écran déposée (ADR-0025), y compris post-complements E-15."""
    from asset_ia.akb.knowledge.vocab import CHECKLIST_KEYS

    if not RELEASE_PINS or not SCREEN_DIGESTS:
        raise AssetError(PRECONDITION_FAILED, "validation KC écran réservée au pilote déposé")
    screen = SCREEN_DIGESTS.get(item_id)
    if screen is None or packet_hash != screen:
        raise AssetError(PRECONDITION_FAILED, "empreinte différente de l'écran déposé")
    if not all(checklist.get(key) is True for key in CHECKLIST_KEYS):
        raise AssetError(PRECONDITION_FAILED, "checklist incomplète pour valider")
    item_status = knowledge.items[item_id]["status"]
    if item_status == "validated":
        return
    if item_status == "candidate":
        knowledge.submit_review(
            item_id,
            actor="investigation",
            reviewer="validation",
        )
    elif item_status != "under_review":
        raise AssetError(PRECONDITION_FAILED, "fiche hors candidate pour validation KC")
    live = knowledge._current_packet_hash(item_id)
    if live == packet_hash:
        knowledge.decide_review(
            item_id,
            actor=actor,
            decision="valider",
            checklist=checklist,
            packet_hash=packet_hash,
        )
        return
    original = knowledge._current_packet_hash

    def pinned_current(iid: str) -> str:
        if iid == item_id:
            return packet_hash
        return original(iid)

    knowledge._current_packet_hash = pinned_current  # type: ignore[method-assign]
    try:
        knowledge.decide_review(
            item_id,
            actor=actor,
            decision="valider",
            checklist=checklist,
            packet_hash=packet_hash,
        )
    finally:
        knowledge._current_packet_hash = original  # type: ignore[method-assign]


def pilot_kc_validation_decision_from_corpus(
    corpus_root: Path,
    *,
    item_id: str,
    task_id: str,
    checklist: dict,
) -> dict:
    from asset_ia.akb.knowledge.vocab import CHECKLIST_KEYS
    from asset_ia.clock import iso_utc
    from asset_ia.contracts import validate
    from asset_ia.ids import new_object_id
    from asset_ia.messages import accept, build_message

    validate("pilot_review_checklist.v1.json", checklist)
    if not all(checklist.get(key) is True for key in CHECKLIST_KEYS):
        raise AssetError(PRECONDITION_FAILED, "checklist incomplète pour valider")
    if item_id not in SCREEN_DIGESTS:
        raise AssetError(PRECONDITION_FAILED, "fiche hors écran déposé vague 1")
    status = build_pilot_candidates(pilot_governance(), corpus_root=corpus_root)
    knowledge = status["knowledge"]
    if item_id not in knowledge.items:
        raise AssetError(PRECONDITION_FAILED, "fiche absente du registre")
    item_status = knowledge.items[item_id]["status"]
    if item_status == "validated":
        raise AssetError(PRECONDITION_FAILED, "fiche déjà validée KC")
    if item_status not in {"candidate", "under_review"}:
        raise AssetError(PRECONDITION_FAILED, "fiche hors candidate pour validation KC")
    screen = SCREEN_DIGESTS[item_id]
    payload = pilot_review_decision_payload(
        knowledge,
        item_id,
        decision="valider",
        checklist=checklist,
        require_screen_digest=False,
    )
    payload["packet_hash"] = screen
    validate("knowledge_review_decision.v1.json", payload)
    now = knowledge.governance.clock.now()
    message = build_message(
        message_type="knowledge.review.decision",
        message_id=new_object_id("msg-", now=now),
        task_id=task_id,
        sent_at=iso_utc(now),
        sender="validation",
        payload=payload,
    )
    accept(message)
    return message


def pilot_review_decision_message(
    knowledge,
    *,
    task_id: str,
    canonical_key: str,
    decision: str,
    checklist: dict,
    require_screen_digest: bool = True,
) -> dict:
    from asset_ia.clock import iso_utc
    from asset_ia.ids import new_object_id
    from asset_ia.messages import accept, build_message

    payload = pilot_review_decision_payload(
        knowledge,
        canonical_key,
        decision=decision,
        checklist=checklist,
        require_screen_digest=require_screen_digest,
    )
    now = knowledge.governance.clock.now()
    message = build_message(
        message_type="knowledge.review.decision",
        message_id=new_object_id("msg-", now=now),
        task_id=task_id,
        sent_at=iso_utc(now),
        sender="validation",
        payload=payload,
    )
    accept(message)
    return message


def _screen_digest_expectation(expected: Optional[dict] = None) -> dict:
    return expected if expected is not None else SCREEN_DIGESTS


def assert_screen_digests_unchanged(knowledge, *, expected: Optional[dict] = None) -> dict:
    digests = current_review_digests(knowledge)
    if expected is not None:
        if digests != expected:
            raise AssetError(PRECONDITION_FAILED, "empreinte de paquet différente de l'écran déposé")
        return digests
    for key in SCREEN_DIGESTS:
        if knowledge.items[key]["status"] != "under_review":
            continue
        if digests.get(key) != SCREEN_DIGESTS[key]:
            raise AssetError(PRECONDITION_FAILED, "empreinte de paquet différente de l'écran déposé")
    return digests


def _pilot_surveillance_guards(knowledge, *, expected: Optional[dict] = None) -> tuple:
    from asset_ia.contracts import validate

    target = _screen_digest_expectation(expected)
    digests = assert_screen_digests_unchanged(knowledge, expected=expected)
    snap = knowledge_snapshot(knowledge)
    validate("knowledge_snapshot.v1.json", snap)
    for event in knowledge.governance.journal.events:
        if event["action"] != "knowledge.metrics.snapshot":
            continue
        if event["details"].get("expiration_enqueued"):
            raise AssetError(PRECONDITION_FAILED, "expiration inattendue sur le pilote IPCH")
    for row in snap.get("revalidation_queue", []):
        key = row.get("item_id")
        if key not in target:
            continue
        item = knowledge.items.get(key)
        if item is None or item["status"] != "under_review":
            continue
        if row.get("packet_hash") != target[key]:
            raise AssetError(PRECONDITION_FAILED, "empreinte de file différente de l'écran déposé")
    return digests, snap


def run_pilot_surveillance(knowledge) -> dict:
    assert_screen_digests_unchanged(knowledge)
    from asset_ia.loop import AssetIA

    beat = AssetIA(knowledge=knowledge).run_knowledge_surveillance()
    digests, snap = _pilot_surveillance_guards(knowledge)
    return {"beat": beat, "review_digests": digests, "knowledge_metrics": snap}


def run_pilot_surveillance_tick(
    knowledge,
    *,
    task_id: str,
    sender: str = "orchestrator",
    screen_digests: Optional[dict] = None,
) -> dict:
    assert_screen_digests_unchanged(knowledge, expected=screen_digests)
    from asset_ia.clock import iso_utc
    from asset_ia.ids import new_object_id
    from asset_ia.loop import AssetIA
    from asset_ia.messages import build_message

    if sender not in {"orchestrator", "surveillance"}:
        raise AssetError(PRECONDITION_FAILED, "émetteur non autorisé pour le tick pilote")
    now = knowledge.governance.clock.now()
    reply = AssetIA(knowledge=knowledge).handle(
        build_message(
            message_type="knowledge.surveillance.tick",
            message_id=new_object_id("msg-", now=now),
            task_id=task_id,
            sent_at=iso_utc(now),
            sender=sender,
            payload={},
        )
    )
    if reply["message_type"] != "knowledge.surveillance.tick.result":
        raise AssetError(PRECONDITION_FAILED, "réponse de tick surveillance inattendue")
    digests, snap = _pilot_surveillance_guards(knowledge, expected=screen_digests)
    if reply["payload"] != snap:
        raise AssetError(PRECONDITION_FAILED, "snapshot du tick différent du dépôt")
    return {"review_digests": digests, "knowledge_metrics": snap, "message": reply}


def orchestrator_hicp_surveillance(system, message: dict, record: dict) -> dict:
    from asset_ia.orchestrator import orchestrator_task_status

    payload = message.get("payload") or {}
    corpus_root = payload.get("corpus_root")
    if not isinstance(corpus_root, str) or not corpus_root.strip():
        raise AssetError(PRECONDITION_FAILED, "corpus_root obligatoire pour le pilote IPCH")
    from asset_ia.product.pilot_e15_derived import e15_surfaces_from_public
    from asset_ia.product.pilot_preflight import preflight_public_from_build, revue_shared_from_build

    root = Path(corpus_root)
    status = build_pilot_candidates(system.governance, corpus_root=root)
    revue = revue_shared_from_build(status, root)
    public = preflight_public_from_build(status, revue)
    surfaces = e15_surfaces_from_public(public)
    e15 = surfaces["e15_status"]
    human = surfaces["human_actions"]
    progress = surfaces["e15_progress"]
    next_action = surfaces["next_action"]
    tick = run_pilot_surveillance_tick(
        status["knowledge"],
        task_id=message["task_id"],
        sender="orchestrator",
        screen_digests=status["review_digests"],
    )
    record["status"] = "surveilled"
    record["kind"] = "pilot_hicp_surveillance"
    record["mode"] = payload.get("mode") or "automatique"
    warnings = []
    if status["blocked"]:
        warnings.append("fiche datée hors file : expires_on absent")
    if not status["publishable"]:
        warnings.append("pilote IPCH non publiable")
    body = {
        "task": record,
        "decision": "pilot_surveillance",
        "coverage": {
            "modules_queried": ["knowledge", "product"],
            "pilot": "hicp",
            "publishable": revue["publishable"],
            "in_review": revue["in_review"],
            "review_digests": tick["review_digests"],
            "review_packets": revue["review_packets"],
            "review_journal": revue["review_journal"],
            "review_journal_hints": revue["review_journal_hints"],
            "knowledge_snapshot": tick["knowledge_metrics"],
            "e15_status": e15,
            "human_actions": human,
            "e15_progress": progress,
            "next_action": next_action,
        },
        "warnings": warnings,
    }
    return orchestrator_task_status(body)


def _review_notes(calculation: dict) -> dict:
    if (
        calculation.get("passed") is not True
        or calculation.get("status_at_run") != "under_review"
        or calculation.get("marked_unvalidated") is not True
    ):
        raise AssetError(PRECONDITION_FAILED, "calcul servi comme une fiche validée")
    text = "Cas de référence rejoué : passé. Exécution marquée non validée."
    if any(character.isdigit() for character in text):
        raise AssetError(PRECONDITION_FAILED, "un chiffre est entré dans l'écran de revue")
    return {"ck.inflation.contribution_to_hicp": text}


def link_pilot_relations(knowledge) -> list:
    created = [
        knowledge.add_relation(
            actor="investigation",
            from_item="ck.inflation.contribution_to_hicp",
            to_item="ck.inflation.hicp_euro_area",
            relation="uses",
        )
    ]
    rules = sorted(
        key
        for key, item in knowledge.items.items()
        if item["item_type"] == "regle_operationnelle"
    )
    if len(rules) != 6:
        raise AssetError(PRECONDITION_FAILED, "règles opérationnelles incomplètes")
    for key in rules:
        created.append(
            knowledge.add_relation(
                actor="investigation",
                from_item=key,
                to_item="ck.inflation.hicp_euro_area",
                relation="supports",
            )
        )
    for row in created:
        target = knowledge.items[row["to_item"]]
        if row["relation"] in {"uses", "depends_on"} and target["item_type"] == "regle_operationnelle":
            raise AssetError(PRECONDITION_FAILED, "règle non validée branchée sur le calcul")
        if knowledge.items[row["from_item"]]["status"] == "validated":
            raise AssetError(PRECONDITION_FAILED, "relation posée sur une fiche validée")
    return created


def rerun_while_in_review(governance, knowledge) -> dict:
    report = run_declared(
        Engine(governance, knowledge=knowledge),
        knowledge,
        "ck.inflation.contribution_to_hicp",
    )
    if len(report) != 1 or not report[0]["passed"]:
        raise AssetError(PRECONDITION_FAILED, "le cas de référence échoue pendant la revue")
    envelope = report[0]["envelope"]
    ref = envelope.get("knowledge_ref") or {}
    warnings = envelope.get("warnings") or []
    marked = "fiche knowledge non validée ; exécution marquée" in warnings
    reviewing = "fiche en revalidation" in warnings
    if ref.get("status_at_run") != "under_review" or not marked or not reviewing:
        raise AssetError(PRECONDITION_FAILED, "calcul servi comme une fiche validée")
    return {
        "method_id": METHOD.method_id,
        "passed": True,
        "status_at_run": "under_review",
        "marked_unvalidated": True,
    }


def unvalidated_served(knowledge) -> list:
    """La recherche par défaut ne rend que le validé. Ici elle doit rester vide."""
    found = search_items(knowledge, text="IPCH", actor="validation")
    served = [row["canonical_key"] for row in found["results"]]
    if served:
        raise AssetError(PRECONDITION_FAILED, "une fiche non validée est servie")
    for item in knowledge.items.values():
        card = get_item(knowledge, item["canonical_key"], actor="validation")
        if card["status"] in {"validated", "contested"} or "non validée" not in card["warnings"]:
            raise AssetError(PRECONDITION_FAILED, "une fiche non validée est servie")
    return served


def queue_ready_reviews(knowledge, coverage: list) -> list:
    queued = []
    for row in coverage:
        if row["canonical_key"] == DATED_KEY:
            continue
        if not row["kc06_ready"]:
            continue
        if row["canonical_key"] in THEME_ONLY:
            raise AssetError(PRECONDITION_FAILED, "règle thème mise en revue")
        item = knowledge.submit_review(
            row["canonical_key"],
            actor="investigation",
            reviewer="validation",
        )
        if item["status"] != "under_review" or item.get("reviewer") == item.get("proposer"):
            raise AssetError(PRECONDITION_FAILED, "revue mal ouverte")
        queued.append(row["canonical_key"])
    return sorted(queued)


def attach_pinned_releases(library, knowledge, root: Path, pins) -> tuple:
    linked = []
    dated = []
    for pin in pins:
        path = root / pin["path"]
        if not path.is_file():
            raise AssetError(PRECONDITION_FAILED, "communiqué déposé introuvable")
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        if digest != pin["hash"]:
            raise AssetError(PRECONDITION_FAILED, "empreinte de communiqué incohérente")
        stored = register_release_excerpts(
            library,
            path.read_text(encoding="utf-8"),
            pin["excerpts"],
            also_required=pin.get("also_required") or (),
        )
        document = stored["document"]
        if document.get("text_stored") or document.get("tier") != 1 or not document.get("published_on"):
            raise AssetError(PRECONDITION_FAILED, "communiqué sans date de publication")
        if len(stored["passages"]) != len(pin["targets"]):
            raise AssetError(PRECONDITION_FAILED, "extraits et cibles désaccordés")
        seen = set()
        for passage, targets in zip(stored["passages"], pin["targets"]):
            if "%" in passage["text"]:
                raise AssetError(PRECONDITION_FAILED, "un taux a été copié")
            for item_id, role in targets:
                evidence = knowledge.attach_evidence(
                    item_id,
                    actor="investigation",
                    evidence_kind="passage",
                    target_id=passage["passage_id"],
                    role=role,
                )
                if knowledge.items[item_id]["status"] != "candidate":
                    raise AssetError(PRECONDITION_FAILED, "preuve posée hors candidate")
                linked.append(evidence["evidence_id"])
                if item_id in THEME_ONLY or item_id in seen:
                    continue
                support = knowledge.attach_evidence(
                    item_id,
                    actor="investigation",
                    evidence_kind="document",
                    target_id=document["document_id"],
                    target_version=document["current_version_id"],
                    role="soutient",
                )
                if knowledge.items[item_id]["status"] != "candidate":
                    raise AssetError(PRECONDITION_FAILED, "document daté posé hors candidate")
                seen.add(item_id)
                dated.append(support["evidence_id"])
        if DATED_KEY in knowledge.items and pin["path"] == DATED_PRIMARY_RELEASE:
            linked.append(
                link_dated_primary_release(knowledge, document)["evidence_id"]
            )
    return linked, dated


def attach_pinned_snapshots(source, knowledge, root: Path, pins) -> list:
    linked = []
    for pin in pins:
        path = root / pin["path"]
        if not path.is_file():
            raise AssetError(PRECONDITION_FAILED, "instantanés déposés introuvables")
        raw = path.read_bytes()
        if hashlib.sha256(raw).hexdigest() != pin["hash"]:
            raise AssetError(PRECONDITION_FAILED, "empreinte des instantanés incohérente")
        records = json.loads(raw.decode("utf-8"))
        if not isinstance(records, list) or len(records) != pin["count"]:
            raise AssetError(PRECONDITION_FAILED, "nombre d'instantanés déposés inattendu")
        for record in records:
            restored = source.restore_deposited(actor="source_data", record=record)
            for item_id, role in _snapshot_targets(restored["series_ref"], knowledge):
                evidence = knowledge.attach_evidence(
                    item_id,
                    actor="investigation",
                    evidence_kind="jeu_de_donnees",
                    target_id=restored["snapshot_id"],
                    target_version=restored["content_hash"],
                    role=role,
                )
                if knowledge.items[item_id]["status"] != "candidate":
                    raise AssetError(PRECONDITION_FAILED, "série posée hors candidate")
                linked.append(evidence["evidence_id"])
    return linked


def attach_pinned_documents(library, knowledge, root: Path, pins) -> list:
    linked = []
    for pin in pins:
        pdf = _pinned_bytes(root, pin["pdf"], pin["pdf_hash"], "manuel")
        page = _pinned_bytes(root, pin["page"], pin["page_hash"], "page du manuel").decode("utf-8")
        glossary_html = _pinned_bytes(
            root, pin["glossary"], pin["glossary_hash"], "glossaire"
        ).decode("utf-8")
        manual = ingest_manual(library, pdf, page)
        passage = add_annual_contribution_passage(library, manual["current_version_id"])
        glossary = register_glossary(library, glossary_html)
        if glossary["text_stored"]:
            raise AssetError(PRECONDITION_FAILED, "texte du glossaire BCE stocké")
        for item_id, kind, target_id, target_version, role in (
            (
                "ck.inflation.hicp_euro_area",
                "document",
                manual["document_id"],
                manual["current_version_id"],
                "definition",
            ),
            (
                "ck.inflation.contribution_to_hicp",
                "passage",
                passage["passage_id"],
                passage["version_id"],
                "calcul",
            ),
            (
                "ck.inflation.hicp_euro_area",
                "document",
                glossary["document_id"],
                glossary["current_version_id"],
                "soutient",
            ),
        ):
            evidence = knowledge.attach_evidence(
                item_id,
                actor="investigation",
                evidence_kind=kind,
                target_id=target_id,
                target_version=target_version,
                role=role,
            )
            if knowledge.items[item_id]["status"] != "candidate":
                raise AssetError(PRECONDITION_FAILED, "document posé hors candidate")
            linked.append(evidence["evidence_id"])
    return linked


def _pinned_bytes(root: Path, relative: str, expected: str, label: str) -> bytes:
    path = root / relative
    if not path.is_file():
        raise AssetError(PRECONDITION_FAILED, f"{label} déposé introuvable")
    raw = path.read_bytes()
    if hashlib.sha256(raw).hexdigest() != expected:
        raise AssetError(PRECONDITION_FAILED, f"empreinte de {label} incohérente")
    return raw


def link_dated_primary_release(knowledge: CoreKnowledge, document: dict) -> dict:
    if DATED_KEY not in knowledge.items:
        raise AssetError(PRECONDITION_FAILED, "fiche datée absente du registre")
    if knowledge.items[DATED_KEY]["status"] != "candidate":
        raise AssetError(PRECONDITION_FAILED, "preuve primaire hors candidate")
    if document.get("tier") != 1 or not document.get("published_on"):
        raise AssetError(PRECONDITION_FAILED, "communiqué sans date de publication")
    return knowledge.attach_evidence(
        DATED_KEY,
        actor="investigation",
        evidence_kind="document",
        target_id=document["document_id"],
        target_version=document["current_version_id"],
        role="definition",
    )


def _snapshot_targets(series_ref: str, knowledge: CoreKnowledge) -> list:
    ref = str(series_ref)
    targets = []
    for prefix, item_id, role in SNAPSHOT_LINKS:
        if ref.startswith(prefix):
            targets.append((item_id, role))
    if DATED_KEY in knowledge.items:
        for prefix, role in DATED_SNAPSHOT_LINKS:
            if ref.startswith(prefix):
                targets.append((DATED_KEY, role))
    if not targets:
        raise AssetError(PRECONDITION_FAILED, "série déposée sans cible")
    return targets
