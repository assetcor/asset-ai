"""Dépôt Core Knowledge. Fiches, preuves versionnées, revue humaine."""

from __future__ import annotations

from datetime import date
from typing import Dict, Optional

from asset_ia.akb.knowledge.vocab import (
    CANONICAL_TEXT_LANGUAGE,
    CHECKLIST_KEYS,
    CK_RELATION_TYPES,
    DEFAULT_LEVEL,
    DEPENDENCY_RELATIONS,
    EVIDENCE_KINDS,
    EVIDENCE_ROLES,
    EXPIRY_TYPES,
    ITEM_TYPES,
    LEVEL_PRIORITY,
    NATURES,
    NATURES_FOR_TYPE,
    REVALIDATION_QUEUE_CLOSED,
    REVALIDATION_QUEUE_OPEN,
    REVALIDATION_TRIGGERS,
    REVIEW_DECISIONS,
    SCOPE_TYPES,
    STATUSES,
    VALIDATION_LEVELS,
    WAVE1_TYPES,
)
from asset_ia.clock import iso_utc
from asset_ia.errors import (
    AMBIGUOUS_INPUT,
    INPUT_INVALID,
    INSUFFICIENT_DATA,
    OUT_OF_DOMAIN,
    PRECONDITION_FAILED,
    AssetError,
)
from asset_ia.governance import Governance
from asset_ia.governance.access import can_write
from asset_ia.ids import require_id

SUPPORTING_ROLES = frozenset({"soutient", "definition", "calcul"})


class CoreKnowledge:
    def __init__(self, governance: Governance, library=None, source_data=None, asset_play=None) -> None:
        self.governance = governance
        self.library = library
        self.source_data = source_data
        self.asset_play = asset_play
        self.items: Dict[str, dict] = {}
        self.versions: Dict[str, dict] = {}
        self.aliases: Dict[str, dict] = {}
        self.evidence: Dict[str, dict] = {}
        self.reviews: Dict[str, dict] = {}
        self.relations: Dict[str, dict] = {}
        self.queue: Dict[str, dict] = {}
        self._evidence_seq = 0
        self._review_seq = 0
        self._relation_seq = 0
        self._queue_seq = 0

    def create_item(
        self,
        *,
        actor: str,
        canonical_key: str,
        item_type: str,
        nature: str,
        title_fr: str,
        title_en: str,
        statement: str,
        limits: Optional[str] = None,
        uncertainties: Optional[str] = None,
        scope: Optional[dict] = None,
        type_payload: Optional[dict] = None,
        expires_on: Optional[str] = None,
        validation_level: Optional[str] = None,
        status: str = "candidate",
        version_label: str = "v1.0",
    ) -> dict:
        try:
            key = require_id(canonical_key, "ck.")
        except AssetError as error:
            raise AssetError(INPUT_INVALID, f"KC-01 : {error.cause}") from error
        if key in self.items:
            raise AssetError(INPUT_INVALID, "KC-01 : clé canonique déjà enregistrée")
        if item_type not in ITEM_TYPES:
            raise AssetError(INPUT_INVALID, "KC-02 : type de fiche inconnu")
        if nature not in NATURES:
            raise AssetError(INPUT_INVALID, "KC-02 : nature inconnue")
        if nature not in NATURES_FOR_TYPE[item_type]:
            raise AssetError(
                PRECONDITION_FAILED,
                "KC-02 : type et nature incompatibles",
            )
        if not title_fr or not str(title_fr).strip():
            raise AssetError(INPUT_INVALID, "KC-03 : title_fr obligatoire")
        if not title_en or not str(title_en).strip():
            raise AssetError(INPUT_INVALID, "KC-03 : title_en obligatoire")
        if not statement or not str(statement).strip():
            raise AssetError(INPUT_INVALID, "KC-03 : énoncé obligatoire")
        if item_type != "definition" and (not limits or not str(limits).strip()):
            raise AssetError(INPUT_INVALID, "KC-03 : limites obligatoires pour ce type")
        if item_type in SCOPE_TYPES and not _scope_present(scope):
            raise AssetError(INPUT_INVALID, "KC-04 : portée obligatoire")
        if item_type in EXPIRY_TYPES and not expires_on:
            raise AssetError(INPUT_INVALID, "KC-12 : date d'expiration obligatoire")
        if _play_observation(type_payload) and item_type != "comportemental_asset_play":
            raise AssetError(
                OUT_OF_DOMAIN,
                "KC-11 : une observation d'Asset Play ne peut devenir qu'un K12",
                alternative="comportemental_asset_play",
            )
        if item_type not in WAVE1_TYPES:
            raise AssetError(OUT_OF_DOMAIN, "type hors vague 1 (ADR-0016)")
        if status not in STATUSES:
            raise AssetError(INPUT_INVALID, "statut de fiche inconnu")
        if status != "candidate":
            raise AssetError(
                PRECONDITION_FAILED,
                "KC-17 : aucun statut validated sans revue datée",
            )
        level = validation_level or DEFAULT_LEVEL[item_type]
        if level not in VALIDATION_LEVELS:
            raise AssetError(INPUT_INVALID, "niveau de validation inconnu")
        if not can_write(actor, key):
            raise AssetError(PRECONDITION_FAILED, "écriture non autorisée")
        expiry = date.fromisoformat(expires_on) if expires_on else None
        version_id = f"{key}-{version_label}"
        self.governance.register_object(
            actor=actor,
            object_id=key,
            object_type="knowledge_item",
            data_class="interne",
            provenance={"author": actor},
            status=status,
            version_label=version_label,
        )
        version = {
            "version_id": version_id,
            "item_id": key,
            "version_label": version_label,
            "title_fr": title_fr.strip(),
            "title_en": title_en.strip(),
            "title_en_is_translation": True,
            "translation_stale": False,
            "statement": statement.strip(),
            "limits": limits.strip() if limits else None,
            "uncertainties": uncertainties.strip() if uncertainties else None,
            "scope": dict(scope) if scope else {},
            "type_payload": dict(type_payload) if type_payload else {},
            "validation_level": level,
            "expires_on": expiry.isoformat() if expiry else None,
            "canonical_language": CANONICAL_TEXT_LANGUAGE,
            "created_by": actor,
            "created_at": iso_utc(self.governance.clock.now()),
        }
        item = {
            "item_id": key,
            "canonical_key": key,
            "item_type": item_type,
            "nature": nature,
            "status": status,
            "current_version_id": version_id,
            "validation_level": level,
            "canonical_language": CANONICAL_TEXT_LANGUAGE,
            "title_en_is_translation": True,
            "aliases": {
                "fr": [{"alias": title_fr.strip(), "kind": "canonique"}],
                "en": [{"alias": title_en.strip(), "kind": "traduction"}],
            },
        }
        self.items[key] = item
        self.versions[version_id] = version
        self.aliases[key] = item["aliases"]
        return dict(item)

    def attach_evidence(
        self,
        item_id: str,
        *,
        actor: str,
        evidence_kind: str,
        target_id: str,
        role: str,
        target_version: Optional[str] = None,
        note: Optional[str] = None,
    ) -> dict:
        item = self._item(item_id)
        if item["status"] != "candidate":
            raise AssetError(PRECONDITION_FAILED, "preuve posée hors candidate")
        return self._record_evidence(
            item,
            actor=actor,
            evidence_kind=evidence_kind,
            target_id=target_id,
            role=role,
            target_version=target_version,
            note=note,
        )

    def _record_evidence(
        self,
        item: dict,
        *,
        actor: str,
        evidence_kind: str,
        target_id: str,
        role: str,
        target_version: Optional[str] = None,
        note: Optional[str] = None,
    ) -> dict:
        item_id = item["item_id"]
        if actor != "investigation" or not can_write(actor, item_id):
            raise AssetError(PRECONDITION_FAILED, "écriture de preuve non autorisée")
        if evidence_kind not in EVIDENCE_KINDS:
            raise AssetError(INPUT_INVALID, "type de preuve inconnu")
        if role not in EVIDENCE_ROLES:
            raise AssetError(INPUT_INVALID, "rôle de preuve inconnu")
        resolved = _resolve_evidence(
            self.library,
            evidence_kind,
            target_id,
            target_version,
            source_data=self.source_data,
            asset_play=self.asset_play,
        )
        self._evidence_seq += 1
        evidence_id = f"{item['current_version_id']}-e{self._evidence_seq:04d}"
        record = {
            "evidence_id": evidence_id,
            "version_id": item["current_version_id"],
            "item_id": item_id,
            "evidence_kind": evidence_kind,
            "target_id": target_id,
            "target_version": resolved,
            "role": role,
            "source_id": self._source_of(evidence_kind, target_id),
            "authors": self._authors_of(evidence_kind, target_id),
            "note": note,
        }
        self.evidence[evidence_id] = record
        self.governance.journal.append(
            actor=actor,
            action="knowledge.evidence.attach",
            object_id=item_id,
            details={"evidence_id": evidence_id, "evidence_kind": evidence_kind},
        )
        return dict(record)

    def submit_review(self, item_id: str, *, actor: str, reviewer: str = "validation") -> dict:
        item = self._item(item_id)
        if actor != "investigation":
            raise AssetError(PRECONDITION_FAILED, "seule l'investigation soumet une revue")
        if item["status"] != "candidate":
            raise AssetError(PRECONDITION_FAILED, "seule une candidate entre en revue")
        version_id = item["current_version_id"]
        links = [row for row in self.evidence.values() if row["version_id"] == version_id]
        if not links:
            raise AssetError(PRECONDITION_FAILED, "KC-05 : aucun lien de preuve résolu")
        proposer = self.versions[version_id]["created_by"]
        if reviewer == proposer:
            raise AssetError(
                PRECONDITION_FAILED,
                "KC-10 : relecteur identique au proposant",
            )
        item["status"] = "under_review"
        item["reviewer"] = reviewer
        item["proposer"] = proposer
        self.governance.objects[item_id]["status"] = "under_review"
        self.governance.journal.append(
            actor=actor,
            action="knowledge.review.assign",
            object_id=item_id,
            details={"reviewer": reviewer},
        )
        return dict(item)

    def decide_review(
        self,
        item_id: str,
        *,
        actor: str,
        decision: str,
        checklist: dict,
        dissent: Optional[str] = None,
        packet_hash: Optional[str] = None,
    ) -> dict:
        item = self._item(item_id)
        if item["status"] != "under_review":
            raise AssetError(PRECONDITION_FAILED, "fiche hors revue")
        if decision not in REVIEW_DECISIONS:
            raise AssetError(INPUT_INVALID, "décision de revue inconnue")
        proposer = item.get("proposer")
        if actor == proposer:
            raise AssetError(
                PRECONDITION_FAILED,
                "KC-10 : relecteur identique au proposant",
            )
        if actor != item.get("reviewer") or actor != "validation":
            raise AssetError(
                PRECONDITION_FAILED,
                "KC-10 : seul le relecteur humain statue",
            )
        checked = _checklist(checklist)
        if decision == "valider" and not all(checked[key] is True for key in CHECKLIST_KEYS):
            raise AssetError(
                PRECONDITION_FAILED,
                "KC-17 : aucun statut validated sans revue datée et checklist complète",
            )
        if decision == "valider":
            if self._has_contrary(item_id) and not (dissent and dissent.strip()):
                raise AssetError(
                    PRECONDITION_FAILED,
                    "avis divergent obligatoire devant une preuve contraire",
                )
            self._require_resolved(item_id)
            revised = self.versions[item["current_version_id"]]
            if revised.get("change_reason"):
                if "impact" not in revised:
                    raise AssetError(PRECONDITION_FAILED, "KC-15 : analyse d'impact absente")
                if list(revised["impact"]) != self._dependency_impact(item_id):
                    raise AssetError(PRECONDITION_FAILED, "KC-15 : analyse d'impact périmée")
            self._require_sources(item)
            from asset_ia.aqe.golden import guard_validation

            guard_validation(self, item_id)
        if decision in {"valider", "rejeter", "complements"}:
            self._require_packet_hash(item_id, packet_hash)
        self._review_seq += 1
        review_id = f"{item['current_version_id']}-r{self._review_seq:04d}"
        now = self.governance.clock.now()
        if decision == "valider":
            new_status = "validated"
            self.versions[item["current_version_id"]]["last_verified_on"] = now.date().isoformat()
        elif decision == "rejeter":
            new_status = "rejected"
        elif decision == "complements":
            new_status = "candidate"
        else:
            raise AssetError(PRECONDITION_FAILED, "décision hors workflow S5.2")
        note = dissent.strip() if isinstance(dissent, str) and dissent.strip() else None
        previous = self.reviews.get(item.get("current_review_id") or "")
        raw_checks = None if previous is None else previous.get("checklist")
        if not isinstance(raw_checks, dict) or any(
            not isinstance(raw_checks.get(key), bool) for key in CHECKLIST_KEYS
        ):
            cited_checks = {key: False for key in CHECKLIST_KEYS}
        else:
            cited_checks = {key: raw_checks[key] for key in CHECKLIST_KEYS}
        record = {
            "review_id": review_id,
            "version_id": item["current_version_id"],
            "proposer": proposer,
            "reviewer": actor,
            "decision": decision,
            "checklist": checked,
            "cited_checklist": cited_checks,
            "cited_decided_at": _cited_decided_at(previous),
            "cited_decision": _cited_decision(previous),
            "dissent": note,
            "decided_at": iso_utc(now),
        }
        if packet_hash:
            record["packet_hash"] = packet_hash
        self.reviews[review_id] = record
        item["status"] = new_status
        item["current_review_id"] = review_id
        self.governance.objects[item_id]["status"] = new_status
        details = {"decision": decision, "review_id": review_id, "status": new_status}
        if packet_hash:
            details["packet_hash"] = packet_hash
        if note:
            details["dissent"] = note
        closed_ids = []
        if decision in {"valider", "rejeter"}:
            closed_ids = self._close_open_revalidation_queue(item_id)
            if closed_ids:
                details["closed_queue_ids"] = closed_ids
        self.governance.journal.append(
            actor=actor,
            action="knowledge.review.decision",
            object_id=item_id,
            details=details,
        )
        result = dict(item)
        if closed_ids:
            result["closed_queue_ids"] = closed_ids
        return result

    def _require_sources(self, item: dict) -> None:
        version_id = item["current_version_id"]
        links = [
            row
            for row in self.evidence.values()
            if row["version_id"] == version_id and row["role"] in SUPPORTING_ROLES
        ]
        targets = {row["target_id"] for row in links}
        level = item["validation_level"]
        if level == "leger":
            enough = len(targets) >= 1
        elif level == "standard":
            enough = len(targets) >= 2 or self._verified_method(item)
        elif level == "fort":
            sources = {row.get("source_id") for row in links if row.get("source_id")}
            enough = len(sources) >= 2
        elif level == "critique":
            enough = any(self._dated_primary(row) for row in links)
        else:
            enough = False
        if not enough:
            raise AssetError(INSUFFICIENT_DATA, "KC-06 : nombre de sources insuffisant")

    def _source_of(self, kind: str, target_id: str) -> Optional[str]:
        if kind == "document" and self.library is not None:
            document = self.library.documents.get(target_id)
            return None if document is None else document.get("source_id")
        if kind == "passage" and self.library is not None:
            passage = self.library.passages.get(target_id)
            if passage is None:
                return None
            document = self.library.documents.get(passage["document_id"])
            return None if document is None else document.get("source_id")
        if kind == "jeu_de_donnees" and self.source_data is not None:
            try:
                snapshot = self.source_data.get_snapshot(target_id)
            except AssetError:
                return None
            return snapshot.get("source_id")
        return None

    def _authors_of(self, kind: str, target_id: str) -> list:
        document = None
        if kind == "document" and self.library is not None:
            document = self.library.documents.get(target_id)
        elif kind == "passage" and self.library is not None:
            passage = self.library.passages.get(target_id)
            if passage is not None:
                document = self.library.documents.get(passage["document_id"])
        if document is None:
            return []
        return [str(name) for name in document.get("authors") or [] if str(name).strip()]

    def _verified_method(self, item: dict) -> bool:
        payload = self.versions[item["current_version_id"]].get("type_payload") or {}
        method_id = payload.get("method_id")
        if not method_id:
            return False
        from asset_ia.aqe.registry import default_registry

        try:
            spec = default_registry().get(method_id)
        except AssetError:
            return False
        return spec.implementation_status == "verifie"

    def _dated_primary(self, link: dict) -> bool:
        if link["evidence_kind"] != "document" or self.library is None:
            return False
        document = self.library.documents.get(link["target_id"])
        version = self.library.versions.get(link["target_version"])
        if document is None or version is None:
            return False
        return document.get("tier") == 1 and bool(version.get("published_on"))

    def register_alias(
        self,
        item_id: str,
        *,
        actor: str,
        language: str,
        alias: str,
        kind: str = "traduction",
    ) -> dict:
        item = self._item(item_id)
        if actor != "investigation" or not can_write(actor, item_id):
            raise AssetError(PRECONDITION_FAILED, "écriture d'alias non autorisée")
        if item["status"] != "candidate":
            raise AssetError(PRECONDITION_FAILED, "alias posé hors candidate")
        if language not in {"fr", "en"}:
            raise AssetError(INPUT_INVALID, "langue d'alias inconnue")
        if kind not in {"canonique", "traduction"}:
            raise AssetError(INPUT_INVALID, "type d'alias inconnu")
        label = alias.strip()
        if not label:
            raise AssetError(INPUT_INVALID, "alias vide")
        if language == "en" and kind != "traduction":
            raise AssetError(AMBIGUOUS_INPUT, "KC-16 : traduction non marquée")
        if language == "fr" and kind == "canonique":
            raise AssetError(AMBIGUOUS_INPUT, "KC-16 : un seul alias canonique")
        if label in self.items and label != item_id:
            raise AssetError(AMBIGUOUS_INPUT, "KC-16 : alias aligné sur une autre clé")
        bucket = item["aliases"].setdefault(language, [])
        if any(row["alias"] == label for row in bucket):
            raise AssetError(INPUT_INVALID, "alias déjà enregistré")
        bucket.append({"alias": label, "kind": kind})
        self.aliases[item_id] = item["aliases"]
        self.governance.journal.append(
            actor=actor,
            action="knowledge.alias.register",
            object_id=item_id,
            details={"language": language, "alias": label},
        )
        return dict(item)

    def contest(
        self,
        item_id: str,
        *,
        actor: str,
        reason: str,
        packet_hash: Optional[str] = None,
    ) -> dict:
        item = self._item(item_id)
        if actor != "validation":
            raise AssetError(PRECONDITION_FAILED, "KC-10 : seul le relecteur humain conteste")
        if item["status"] != "validated":
            raise AssetError(PRECONDITION_FAILED, "seule une fiche validated devient contested")
        note = reason.strip() if reason else ""
        if not note:
            raise AssetError(INPUT_INVALID, "motif de contestation obligatoire")
        details = self._cite_decision(
            item,
            actor=actor,
            decision="contester",
            packet_hash=packet_hash,
            details={"reason": note},
        )
        item["status"] = "contested"
        item["contest_reason"] = note
        self.governance.objects[item_id]["status"] = "contested"
        self.governance.journal.append(
            actor=actor,
            action="knowledge.contest",
            object_id=item_id,
            details=details,
        )
        return dict(item)

    def delete_item(self, item_id: str, *, actor: str) -> None:
        self._item(item_id)
        if actor != "validation":
            raise AssetError(PRECONDITION_FAILED, "KC-10 : seul le relecteur humain statue")
        raise AssetError(
            PRECONDITION_FAILED,
            "T-KN-09 : aucune suppression ; déprécier",
        )

    def deprecate(
        self,
        item_id: str,
        *,
        actor: str,
        reason: Optional[str] = None,
        replacement: Optional[str] = None,
        packet_hash: Optional[str] = None,
    ) -> dict:
        item = self._item(item_id)
        if actor != "validation":
            raise AssetError(PRECONDITION_FAILED, "KC-10 : seul le relecteur humain déprécie")
        if item["status"] not in {"validated", "contested"}:
            raise AssetError(PRECONDITION_FAILED, "seules validated et contested se déprécient")
        note = reason.strip() if reason else ""
        target = replacement.strip() if replacement else ""
        if not note and not target:
            raise AssetError(INPUT_INVALID, "KC-18 : remplaçant ou motif obligatoire")
        if target:
            if target == item_id:
                raise AssetError(INPUT_INVALID, "KC-18 : remplaçant distinct obligatoire")
            self._item(target)
        details = self._cite_decision(
            item,
            actor=actor,
            decision="deprecier",
            packet_hash=packet_hash,
            details={"replacement": target or None, "reason": note or None},
        )
        if target:
            item["replacement"] = target
        if note:
            item["deprecation_reason"] = note
        item["status"] = "deprecated"
        self.governance.objects[item_id]["status"] = "deprecated"
        self.governance.journal.append(
            actor=actor,
            action="knowledge.deprecate",
            object_id=item_id,
            details=details,
        )
        return dict(item)

    def add_relation(
        self,
        *,
        actor: str,
        from_item: str,
        to_item: str,
        relation: str,
        note: Optional[str] = None,
    ) -> dict:
        if actor != "investigation" or not can_write(actor, from_item):
            raise AssetError(PRECONDITION_FAILED, "écriture de relation non autorisée")
        if from_item == to_item:
            raise AssetError(INPUT_INVALID, "KC-13 : une fiche ne dépend pas d'elle-même")
        if relation not in CK_RELATION_TYPES:
            raise AssetError(INPUT_INVALID, "type de relation inconnu")
        source = self._item(from_item)
        target_item = self._item(to_item)
        target_version = self.versions[target_item["current_version_id"]]
        impact_refresh = (
            relation in DEPENDENCY_RELATIONS
            and target_item["status"] == "under_review"
            and "impact" in target_version
        )
        if not impact_refresh and (
            source["status"] != "candidate" or target_item["status"] != "candidate"
        ):
            if source["status"] == "under_review" or target_item["status"] == "under_review":
                raise AssetError(PRECONDITION_FAILED, "relation posée pendant la revue")
            raise AssetError(PRECONDITION_FAILED, "relation posée hors candidate")
        if _would_cycle(self.relations, from_item, to_item, relation):
            raise AssetError(PRECONDITION_FAILED, "KC-13 : dépendance cyclique")
        self._relation_seq += 1
        relation_id = f"ckrel-{self._relation_seq:04d}"
        record = {
            "relation_id": relation_id,
            "from_item": from_item,
            "to_item": to_item,
            "relation": relation,
            "note": note,
        }
        self.relations[relation_id] = record
        details = {"relation_id": relation_id, "to_item": to_item, "relation": relation}
        target = self.versions[self.items[to_item]["current_version_id"]]
        if relation in DEPENDENCY_RELATIONS and "impact" in target:
            target["impact"] = self._dependency_impact(to_item)
            details["impact"] = target["impact"]
            self._mark_for_review(
                from_item,
                actor=actor,
                trigger="dependency_changed",
                packet_hash=self._current_packet_hash(from_item),
            )
        self.governance.journal.append(
            actor=actor,
            action="knowledge.relation.add",
            object_id=from_item,
            details=details,
        )
        return dict(record)

    def revise_item(
        self,
        item_id: str,
        *,
        actor: str,
        statement: str,
        change_reason: str,
        packet_hash: Optional[str] = None,
    ) -> dict:
        item = self._item(item_id)
        if actor != "investigation" or not can_write(actor, item_id):
            raise AssetError(PRECONDITION_FAILED, "révision non autorisée")
        if not statement or not str(statement).strip():
            raise AssetError(INPUT_INVALID, "KC-03 : énoncé obligatoire")
        if not change_reason or not str(change_reason).strip():
            raise AssetError(INPUT_INVALID, "motif de révision obligatoire")
        if item["status"] in {"validated", "contested"}:
            self._require_packet_hash(item_id, packet_hash)
        current = self.versions[item["current_version_id"]]
        if statement.strip() == current["statement"]:
            raise AssetError(INPUT_INVALID, "KC-14 : aucun changement de version")
        carried = [
            row
            for row in self.evidence.values()
            if row["version_id"] == item["current_version_id"]
        ]
        impact = self._dependency_impact(item_id)
        major = _major_label(current["version_label"])
        version_id = f"{item_id}-{major}"
        version = dict(current)
        version.update(
            {
                "version_id": version_id,
                "version_label": major,
                "statement": statement.strip(),
                "change_reason": change_reason.strip(),
                "created_by": actor,
                "created_at": iso_utc(self.governance.clock.now()),
                "last_verified_on": None,
                "impact": impact,
            }
        )
        self.versions[version_id] = version
        item["current_version_id"] = version_id
        item["status"] = "under_review"
        item.pop("review_note", None)
        self.governance.objects[item_id]["status"] = "under_review"
        for row in carried:
            self._record_evidence(
                item,
                actor=actor,
                evidence_kind=row["evidence_kind"],
                target_id=row["target_id"],
                role=row["role"],
                target_version=row["target_version"],
                note=row.get("note"),
            )
        for relation in self.relations.values():
            if relation["to_item"] == item_id and relation["relation"] in DEPENDENCY_RELATIONS:
                dependent = relation["from_item"]
                self._mark_for_review(
                    dependent,
                    actor=actor,
                    trigger="dependency_changed",
                    packet_hash=self._current_packet_hash(dependent),
                )
        details = {"version_id": version_id, "version_label": major, "impact": impact}
        if isinstance(packet_hash, str) and packet_hash:
            details["packet_hash"] = packet_hash
        self.governance.journal.append(
            actor=actor,
            action="knowledge.item.revise",
            object_id=item_id,
            details=details,
        )
        from asset_ia.aqe.propagate import on_fiche_revised

        on_fiche_revised(self, item_id)
        return dict(item)

    def scan_expiries(
        self,
        *,
        actor: str,
        as_of: Optional[date] = None,
        packet_hashes: Optional[dict] = None,
    ) -> list:
        if actor != "surveillance":
            raise AssetError(PRECONDITION_FAILED, "scan d'expiration : surveillance seulement")
        day = as_of or self.governance.clock.now().date()
        targets = []
        for item in self.items.values():
            if item["status"] not in {"validated", "contested"}:
                continue
            version = self.versions[item["current_version_id"]]
            expires = version.get("expires_on")
            if not expires:
                continue
            if date.fromisoformat(expires) <= day:
                targets.append(item["item_id"])
        self._require_packet_hashes(targets, packet_hashes)
        queued = []
        for item_id in targets:
            queued.append(
                self._enqueue(
                    item_id,
                    "expiration",
                    actor=actor,
                    packet_hash=(packet_hashes or {}).get(item_id),
                )
            )
        return queued

    def flag_retraction(
        self,
        *,
        actor: str,
        document_id: str,
        packet_hashes: Optional[dict] = None,
    ) -> list:
        if actor != "surveillance":
            raise AssetError(PRECONDITION_FAILED, "rétractation knowledge : surveillance seulement")
        if self.library is None:
            raise AssetError(PRECONDITION_FAILED, "library absente")
        document = self.library.documents.get(document_id)
        if document is None:
            raise AssetError(INPUT_INVALID, "document inconnu")
        if document.get("retraction_status") in {None, "aucune_alerte"}:
            raise AssetError(PRECONDITION_FAILED, "document sans alerte de rétractation")
        targets = []
        seen = set()
        for row in self.evidence.values():
            if row["evidence_kind"] != "document" or row["target_id"] != document_id:
                continue
            item_id = row["item_id"]
            if item_id in seen:
                continue
            seen.add(item_id)
            item = self.items[item_id]
            if item["current_version_id"] != row["version_id"]:
                continue
            if item["status"] not in {"validated", "contested"}:
                continue
            targets.append(item_id)
        self._require_packet_hashes(targets, packet_hashes)
        flagged = []
        for item_id in targets:
            flagged.append(
                self._mark_for_review(
                    item_id,
                    actor=actor,
                    trigger="retraction",
                    packet_hash=(packet_hashes or {}).get(item_id),
                )
            )
        return flagged

    def flag_contradiction(
        self,
        *,
        actor: str,
        relation_id: str,
        packet_hashes: Optional[dict] = None,
    ) -> list:
        if actor != "surveillance":
            raise AssetError(PRECONDITION_FAILED, "contradiction knowledge : surveillance seulement")
        if self.library is None:
            raise AssetError(PRECONDITION_FAILED, "library absente")
        relation = self.library.relations.get(relation_id)
        if relation is None or relation["relation"] != "contradicts":
            raise AssetError(INPUT_INVALID, "relation contradicts introuvable")
        docs = {relation["from_id"], relation["to_id"]}
        targets = []
        for item_id in self._items_citing(docs):
            item = self.items[item_id]
            if item["status"] not in {"validated", "under_review"}:
                continue
            targets.append(item_id)
        self._require_packet_hashes(targets, packet_hashes)
        flagged = []
        for item_id in targets:
            item = self.items[item_id]
            item["status"] = "contested"
            self.governance.objects[item_id]["status"] = "contested"
            divergence = {
                "divergence_id": relation.get("divergence_id"),
                "relation_id": relation_id,
                "from_id": relation["from_id"],
                "to_id": relation["to_id"],
            }
            item.setdefault("divergences", []).append(divergence)
            self._enqueue(
                item_id,
                "contradiction",
                actor=actor,
                packet_hash=self._current_packet_hash(item_id),
            )
            flagged.append(dict(item))
        return flagged

    def flag_source_update(
        self,
        *,
        actor: str,
        document_id: str,
        packet_hashes: Optional[dict] = None,
    ) -> list:
        if actor != "surveillance":
            raise AssetError(PRECONDITION_FAILED, "mise à jour de source : surveillance seulement")
        if self.library is None:
            raise AssetError(PRECONDITION_FAILED, "library absente")
        document = self.library.documents.get(document_id)
        if document is None:
            raise AssetError(INPUT_INVALID, "document inconnu")
        current = document["current_version_id"]
        targets = []
        updates = {}
        for row in self.evidence.values():
            if row["evidence_kind"] != "document" or row["target_id"] != document_id:
                continue
            if row["target_version"] == current:
                continue
            item = self.items[row["item_id"]]
            if item["current_version_id"] != row["version_id"]:
                continue
            if item["status"] not in {"validated", "contested"}:
                continue
            item_id = item["item_id"]
            if item_id in updates:
                continue
            updates[item_id] = {
                "document_id": document_id,
                "evidence_version": row["target_version"],
                "current_version": current,
            }
            targets.append(item_id)
        self._require_packet_hashes(targets, packet_hashes)
        queued = []
        for item_id in targets:
            self.items[item_id]["source_updated"] = updates[item_id]
            queued.append(
                self._enqueue(
                    item_id,
                    "source_updated",
                    actor=actor,
                    packet_hash=self._current_packet_hash(item_id),
                )
            )
        return queued

    def _items_citing(self, document_ids) -> list:
        seen = []
        for row in self.evidence.values():
            if row["evidence_kind"] != "document" or row["target_id"] not in document_ids:
                continue
            item_id = row["item_id"]
            if item_id in seen:
                continue
            item = self.items[item_id]
            if item["current_version_id"] != row["version_id"]:
                continue
            seen.append(item_id)
        return seen

    def _has_contrary(self, item_id: str) -> bool:
        version_id = self.items[item_id]["current_version_id"]
        for row in self.evidence.values():
            if row["version_id"] == version_id and row["role"] == "contredit":
                return True
        for row in self.relations.values():
            if row["relation"] == "contradicts" and item_id in {row["from_item"], row["to_item"]}:
                return True
        return False

    def _dependency_impact(self, item_id: str) -> list:
        return sorted(
            {
                row["from_item"]
                for row in self.relations.values()
                if row["to_item"] == item_id and row["relation"] in DEPENDENCY_RELATIONS
            }
        )

    def _cite_decision(
        self,
        item: dict,
        *,
        actor: str,
        decision: str,
        packet_hash: Optional[str],
        details: dict,
    ) -> dict:
        self._require_packet_hash(item["item_id"], packet_hash)
        self._review_seq += 1
        review_id = f"{item['current_version_id']}-r{self._review_seq:04d}"
        previous = self.reviews.get(item.get("current_review_id") or "")
        record = {
            "review_id": review_id,
            "version_id": item["current_version_id"],
            "reviewer": actor,
            "decision": decision,
            "packet_hash": packet_hash,
            "cited_status": item["status"],
            "cited_decided_at": _cited_decided_at(previous),
            "cited_decision": _cited_decision(previous),
            "decided_at": iso_utc(self.governance.clock.now()),
        }
        if previous is not None:
            raw_checks = previous.get("checklist")
            if isinstance(raw_checks, dict) and all(
                isinstance(raw_checks.get(key), bool) for key in CHECKLIST_KEYS
            ):
                record["checklist"] = {key: raw_checks[key] for key in CHECKLIST_KEYS}
            dissent = previous.get("dissent")
            if isinstance(dissent, str) and dissent.strip():
                record["dissent"] = dissent.strip()
        self.reviews[review_id] = record
        item["current_review_id"] = review_id
        stored = dict(details)
        stored["packet_hash"] = packet_hash
        return stored

    def _current_packet_hash(self, item_id: str) -> str:
        from asset_ia.akb.knowledge.review import packet_digest, review_packet

        return packet_digest(review_packet(self, item_id, actor="validation"))

    def _require_packet_hash(self, item_id: str, packet_hash: Optional[str]) -> None:
        if not isinstance(packet_hash, str) or not packet_hash:
            raise AssetError(PRECONDITION_FAILED, "empreinte du paquet absente")
        if packet_hash != self._current_packet_hash(item_id):
            raise AssetError(PRECONDITION_FAILED, "paquet de revue périmé")

    def _require_packet_hashes(self, item_ids, packet_hashes) -> None:
        needed = list(dict.fromkeys(item_ids))
        if not needed:
            return
        if not isinstance(packet_hashes, dict):
            raise AssetError(PRECONDITION_FAILED, "empreinte du paquet absente")
        for item_id in needed:
            self._require_packet_hash(item_id, packet_hashes.get(item_id))

    def _require_resolved(self, item_id: str) -> None:
        for relation in self.relations.values():
            if relation["from_item"] != item_id or relation["relation"] not in DEPENDENCY_RELATIONS:
                continue
            if self.items[relation["to_item"]]["status"] != "validated":
                raise AssetError(PRECONDITION_FAILED, "dépendance non résolue")

    def _mark_for_review(
        self,
        item_id: str,
        *,
        actor: str,
        trigger: str,
        packet_hash: Optional[str] = None,
    ) -> dict:
        item = self._item(item_id)
        if item["status"] in {"validated", "contested"}:
            self._require_packet_hash(item_id, packet_hash)
            item["status"] = "under_review"
            self.governance.objects[item_id]["status"] = "under_review"
            packet_hash = self._current_packet_hash(item_id)
        self._enqueue(item_id, trigger, actor=actor, packet_hash=packet_hash)
        return dict(item)

    def open_revalidation_alerts(self, item_id: str) -> list:
        self._item(item_id)
        rows = [
            {
                "queue_id": row["queue_id"],
                "trigger": row["trigger"],
                "packet_hash": row["packet_hash"],
            }
            for row in self.queue.values()
            if row["item_id"] == item_id and row["status"] == REVALIDATION_QUEUE_OPEN
        ]
        rows.sort(key=lambda row: (row["trigger"], row["queue_id"]))
        return rows

    def open_queue_rows(
        self,
        *,
        item_ids: Optional[set] = None,
        triggers: Optional[set] = None,
    ) -> list:
        rows = []
        for row in self.queue.values():
            if row["status"] != REVALIDATION_QUEUE_OPEN:
                continue
            if item_ids is not None and row["item_id"] not in item_ids:
                continue
            if triggers is not None and row["trigger"] not in triggers:
                continue
            rows.append(
                {
                    "item_id": row["item_id"],
                    "queue_id": row["queue_id"],
                    "trigger": row["trigger"],
                    "packet_hash": row["packet_hash"],
                }
            )
        rows.sort(key=lambda row: (row["item_id"], row["queue_id"]))
        return rows

    def _close_open_revalidation_queue(self, item_id: str) -> list:
        self._item(item_id)
        closed = []
        for row in self.queue.values():
            if row["item_id"] == item_id and row["status"] == REVALIDATION_QUEUE_OPEN:
                row["status"] = REVALIDATION_QUEUE_CLOSED
                closed.append(row["queue_id"])
        closed.sort()
        return closed

    def _enqueue(
        self,
        item_id: str,
        trigger: str,
        *,
        actor: str,
        packet_hash: Optional[str] = None,
    ) -> dict:
        if trigger not in REVALIDATION_TRIGGERS:
            raise AssetError(INPUT_INVALID, "déclencheur de revalidation inconnu")
        for existing in self.queue.values():
            if (
                existing["item_id"] == item_id
                and existing["trigger"] == trigger
                and existing["status"] == REVALIDATION_QUEUE_OPEN
            ):
                self._require_packet_hash(item_id, packet_hash)
                if existing.get("packet_hash") != packet_hash:
                    existing["packet_hash"] = packet_hash
                return dict(existing)
        self._require_packet_hash(item_id, packet_hash)
        item = self._item(item_id)
        self._queue_seq += 1
        queue_id = f"ckq-{self._queue_seq:04d}"
        record = {
            "queue_id": queue_id,
            "item_id": item_id,
            "trigger": trigger,
            "raised_at": iso_utc(self.governance.clock.now()),
            "priority": LEVEL_PRIORITY[item["validation_level"]],
            "status": REVALIDATION_QUEUE_OPEN,
            "packet_hash": packet_hash,
        }
        self.queue[queue_id] = record
        self.governance.journal.append(
            actor=actor,
            action="knowledge.revalidation.alert",
            object_id=item_id,
            details={
                "queue_id": queue_id,
                "trigger": trigger,
                "packet_hash": packet_hash,
            },
        )
        return dict(record)

    def _item(self, item_id: str) -> dict:
        record = self.items.get(item_id)
        if record is None:
            raise AssetError(INPUT_INVALID, "fiche inconnue")
        return record


def _play_observation(payload: Optional[dict]) -> bool:
    if not isinstance(payload, dict):
        return False
    report_id = payload.get("report_id")
    if isinstance(report_id, str) and report_id.startswith("apr-"):
        return True
    if payload.get("source") == "asset_play":
        return True
    if "n_subjects" in payload:
        return True
    return False


def _would_cycle(relations: dict, from_item: str, to_item: str, relation: str) -> bool:
    if relation not in DEPENDENCY_RELATIONS:
        return False
    stack = [to_item]
    seen = set()
    while stack:
        node = stack.pop()
        if node == from_item:
            return True
        if node in seen:
            continue
        seen.add(node)
        for row in relations.values():
            if row["from_item"] == node and row["relation"] in DEPENDENCY_RELATIONS:
                stack.append(row["to_item"])
    return False


def _major_label(label: str) -> str:
    if not label.startswith("v") or "." not in label[1:]:
        raise AssetError(INPUT_INVALID, "KC-14 : version_label illisible")
    major = int(label[1:].split(".", 1)[0])
    return f"v{major + 1}.0"


def _cited_decision(previous):
    if not isinstance(previous, dict):
        return None
    value = previous.get("decision")
    if isinstance(value, str) and value.strip():
        return value.strip()
    return None


def _cited_decided_at(previous):
    if not isinstance(previous, dict):
        return None
    value = previous.get("decided_at")
    if isinstance(value, str) and value.strip():
        return value.strip()
    return None


def _checklist(value: object) -> dict:
    if not isinstance(value, dict):
        raise AssetError(INPUT_INVALID, "checklist obligatoire")
    missing = [key for key in CHECKLIST_KEYS if key not in value]
    if missing:
        raise AssetError(INPUT_INVALID, f"KC-17 : critère manquant : {missing[0]}")
    stored = {}
    for key in CHECKLIST_KEYS:
        flag = value[key]
        if not isinstance(flag, bool):
            raise AssetError(INPUT_INVALID, f"critère {key} invalide")
        stored[key] = bool(flag)
    return stored


def _resolve_evidence(
    library,
    kind: str,
    target_id: str,
    target_version: Optional[str],
    source_data=None,
    asset_play=None,
) -> Optional[str]:
    if kind == "methode_aqe":
        from asset_ia.aqe.registry import default_registry

        try:
            default_registry().get(target_id)
        except AssetError as error:
            raise AssetError(PRECONDITION_FAILED, "KC-05 : méthode AQE de preuve introuvable") from error
        return target_version
    if kind == "jeu_de_donnees":
        if source_data is None:
            raise AssetError(PRECONDITION_FAILED, "KC-05 : jeu de données introuvable")
        try:
            snapshot = source_data.get_snapshot(target_id)
        except AssetError as error:
            raise AssetError(PRECONDITION_FAILED, "KC-05 : jeu de données introuvable") from error
        digest = snapshot["content_hash"]
        if target_version and target_version != digest:
            raise AssetError(PRECONDITION_FAILED, "KC-05 : version de jeu de données introuvable")
        return digest
    if kind == "rapport_asset_play":
        if asset_play is None:
            raise AssetError(PRECONDITION_FAILED, "KC-05 : rapport Asset Play introuvable")
        report = asset_play.by_id.get(target_id)
        if report is None:
            raise AssetError(PRECONDITION_FAILED, "KC-05 : rapport Asset Play introuvable")
        digest = report["hash"]
        if target_version and target_version != digest:
            raise AssetError(PRECONDITION_FAILED, "KC-05 : version de rapport introuvable")
        return digest
    if library is None:
        raise AssetError(
            PRECONDITION_FAILED,
            "KC-05 : lien de preuve introuvable (library absente)",
        )
    if kind == "document":
        document = library.documents.get(target_id)
        if document is None:
            raise AssetError(PRECONDITION_FAILED, "KC-05 : document de preuve introuvable")
        version_id = target_version or document["current_version_id"]
        version = library.versions.get(version_id)
        if version is None or version["document_id"] != target_id:
            raise AssetError(PRECONDITION_FAILED, "KC-05 : version de preuve introuvable")
        return version_id
    if kind == "passage":
        passage = library.passages.get(target_id)
        if passage is None:
            raise AssetError(PRECONDITION_FAILED, "KC-05 : passage de preuve introuvable")
        return passage["version_id"]
    if kind == "etude_interne":
        if target_id not in library.studies:
            raise AssetError(PRECONDITION_FAILED, "KC-05 : étude de preuve introuvable")
        return target_version
    raise AssetError(PRECONDITION_FAILED, "KC-05 : type de preuve non résolu")


def _scope_present(scope: Optional[dict]) -> bool:
    if not isinstance(scope, dict) or not scope:
        return False
    for key in ("countries", "period", "jurisdiction", "data", "population"):
        value = scope.get(key)
        if value:
            return True
    return False
