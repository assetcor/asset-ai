"""Registre de gouvernance. Module 4, socle minimal (étapes 2 à 5 et prévisions).

Les objets référencent sans copier leur contenu. La provenance exigée à
l'enregistrement (GC-02) est portée par l'objet en mémoire et par le journal :
la table gov_objects de la section 13 n'a pas de colonne pour elle.
"""

from __future__ import annotations

import hashlib
import re
from datetime import date, datetime, timezone
from decimal import Decimal
from pathlib import Path
from typing import Optional

from asset_ia.clock import Clock, ensure_utc, iso_utc
from asset_ia.errors import (
    CODES,
    INPUT_INVALID,
    OUT_OF_DOMAIN,
    PRECONDITION_FAILED,
    AssetError,
)
from asset_ia.governance.access import (
    MODULES,
    RELATION_WRITERS,
    can_read,
    can_write,
    require_actor,
)
from asset_ia.governance.hashing import fingerprint
from asset_ia.governance.journal import EventLog
from asset_ia.ids import module_of, new_object_id, require_id
from asset_ia.values import freeze, reject_floats

RELATION_TYPES = frozenset(
    {
        "uses",
        "cites",
        "derived_from",
        "supports",
        "contradicts",
        "supersedes",
        "produced_by",
        "computed_with",
        "reviewed_in",
        "part_of",
    }
)
DATA_CLASSES = frozenset({"public", "interne", "confidentiel", "donnees_joueurs"})
AUDIENCES = frozenset({"ia_de_code", "agent_runtime"})
TERMINAL_RUN = frozenset({"succeeded", "failed", "refused"})
SOURCE_ACTORS = frozenset({"orchestrator", "surveillance"})
PROVIDER_KINDS = frozenset({"documents", "donnees", "actualites", "interne"})
ACCESS_METHODS = frozenset({"api", "oai_pmh", "rss", "bulk", "manuel"})
LICENSE_CLASSES = frozenset({"libre", "public_protege", "restreint", "interne"})
HEALTH_STATUSES = frozenset({"ok", "degrade", "en_panne"})
SOURCE_ID_RE = re.compile(r"^[a-z][a-z0-9_]{1,62}$")
TERMS_MAX_AGE_DAYS = 30


def _text(value: object, label: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise AssetError(INPUT_INVALID, f"{label} est obligatoire")
    return value


def _quantity(value: object, label: str) -> dict:
    if not isinstance(value, dict) or not value.get("unit"):
        raise AssetError(INPUT_INVALID, f"{label} exige une unité")
    frozen = freeze(value)
    reject_floats(frozen, label)
    return frozen


class Governance:
    def __init__(self, clock: Optional[Clock] = None, *, allow_test_sources: bool = True) -> None:
        self.clock = clock or Clock()
        self.allow_test_sources = allow_test_sources
        self.journal = EventLog(self.clock)
        self.objects = {}
        self.relations = []
        self.runs = {}
        self.manifests = {}
        self.forecasts = {}
        self.outcomes = {}
        self.skills = {}
        self.sources = {}
        self.report_archives = {}
        self.cost_alerts = []
        self.incidents = []
        self.writes_halted = False
        self._forecast_order = []
        self._relation_seq = 0

    def register_object(
        self,
        *,
        actor: str,
        object_id: str,
        object_type: str,
        data_class: str,
        provenance: Optional[dict],
        status: Optional[str] = None,
        version_label: Optional[str] = None,
    ) -> dict:
        require_id(object_id)
        module = module_of(object_id)
        if module is None:
            raise AssetError(INPUT_INVALID, "identifiant au mauvais préfixe")
        if not can_write(actor, object_id):
            raise AssetError(PRECONDITION_FAILED, "écriture non autorisée")
        if data_class == "donnees_joueurs":
            raise AssetError(OUT_OF_DOMAIN, "données de joueurs exclues du registre")
        if data_class not in DATA_CLASSES:
            raise AssetError(INPUT_INVALID, "classe de données inconnue")
        if object_id in self.objects:
            raise AssetError(INPUT_INVALID, "identifiant déjà utilisé")
        origin = self._provenance(provenance)
        _text(object_type, "object_type")
        record = {
            "object_id": object_id,
            "module": module,
            "object_type": object_type,
            "status": status,
            "version_label": version_label,
            "data_class": data_class,
            "created_at": iso_utc(self.clock.now()),
            "provenance": origin,
        }
        self.objects[object_id] = record
        self.journal.append(
            actor=actor,
            action="object.register",
            object_id=object_id,
            details={"module": module, "version_label": version_label, "provenance": origin},
        )
        if origin.get("run_id"):
            self._link(actor, object_id, origin["run_id"], "produced_by")
        return dict(record)

    def add_relation(self, *, actor: str, from_id: str, to_id: str, relation: str) -> dict:
        if actor not in RELATION_WRITERS:
            raise AssetError(PRECONDITION_FAILED, "relation non autorisée pour ce composant")
        return self._link(actor, from_id, to_id, relation)

    def read(self, *, actor: str, object_id: str) -> dict:
        require_id(object_id)
        record = self.objects.get(object_id)
        if record is None:
            raise AssetError(PRECONDITION_FAILED, "objet inconnu")
        if not can_read(actor, record["module"]):
            self.journal.append(
                actor=actor,
                action="access.refused",
                object_id=object_id,
                details={},
            )
            raise AssetError(PRECONDITION_FAILED, "lecture non autorisée")
        if record["data_class"] == "confidentiel":
            self.journal.append(
                actor=actor,
                action="access.confidential",
                object_id=object_id,
                details={},
            )
        return dict(record)

    def search(self, *, actor: str, ranked: list) -> list:
        require_actor(actor)
        visible = []
        for hit in ranked:
            record = self.objects.get(hit["object_id"])
            if record is None:
                continue
            if not can_read(actor, record["module"]):
                continue
            visible.append(dict(hit))
        visible.sort(key=lambda item: item["score"], reverse=True)
        return visible

    def reconcile(self, module: str, module_ids: set) -> dict:
        if module not in MODULES:
            raise AssetError(INPUT_INVALID, f"module inconnu : {module}")
        registered = {
            object_id
            for object_id, record in self.objects.items()
            if record["module"] == module
        }
        present = set(module_ids)
        missing_in_registry = sorted(present - registered)
        missing_in_module = sorted(registered - present)
        return {
            "consistent": not missing_in_registry and not missing_in_module,
            "missing_in_registry": missing_in_registry,
            "missing_in_module": missing_in_module,
        }

    def require_consistent(self, module: str, module_ids: set) -> dict:
        report = self.reconcile(module, module_ids)
        if not report["consistent"]:
            raise AssetError(PRECONDITION_FAILED, "registre désynchronisé")
        return report

    def start_run(
        self,
        *,
        actor: str,
        task_id: str,
        component: str,
        inputs: list,
        skill_id: str,
        skill_version: str,
        model: Optional[str] = None,
        model_version: Optional[str] = None,
    ) -> str:
        require_id(task_id, "task-")
        require_id(skill_id, "skill.")
        _text(component, "component")
        _text(skill_version, "skill_version")
        if (skill_id, skill_version) in self.skills:
            self.verify_skill(skill_id, skill_version)
        clean_inputs = [require_id(item) for item in inputs]
        run_id = new_object_id("run-", now=self.clock.now())
        self.runs[run_id] = {
            "run_id": run_id,
            "task_id": task_id,
            "component": component,
            "model": model,
            "model_version": model_version,
            "skill_id": skill_id,
            "skill_version": skill_version,
            "inputs": clean_inputs,
            "outputs": [],
            "tokens_in": None,
            "tokens_out": None,
            "cost_usd": None,
            "started_at": iso_utc(self.clock.now()),
            "finished_at": None,
            "status": "started",
            "error_code": None,
        }
        try:
            self.register_object(
                actor=actor,
                object_id=run_id,
                object_type="execution",
                data_class="interne",
                provenance={"author": actor},
                version_label=skill_version,
            )
        except AssetError:
            del self.runs[run_id]
            raise
        return run_id

    def finish_run(
        self,
        run_id: str,
        *,
        actor: str,
        status: str,
        error_code: Optional[str] = None,
        outputs: Optional[list] = None,
        tokens_in: Optional[int] = None,
        tokens_out: Optional[int] = None,
        cost_usd: Optional[object] = None,
        cost_kind: Optional[str] = None,
        service: Optional[str] = None,
    ) -> dict:
        require_id(run_id, "run-")
        require_actor(actor)
        run = self.runs.get(run_id)
        if run is None:
            raise AssetError(PRECONDITION_FAILED, "exécution inconnue")
        if run["status"] != "started":
            raise AssetError(PRECONDITION_FAILED, "exécution déjà close")
        if status not in TERMINAL_RUN:
            raise AssetError(INPUT_INVALID, "statut d'exécution inconnu")
        if status == "succeeded" and error_code is not None:
            raise AssetError(INPUT_INVALID, "un succès n'a pas de code d'erreur")
        if status != "succeeded" and error_code not in CODES:
            raise AssetError(INPUT_INVALID, "une exécution échouée exige un code typé")
        clean_outputs = [require_id(item) for item in (outputs or [])]
        run["status"] = status
        run["finished_at"] = iso_utc(self.clock.now())
        run["error_code"] = error_code
        run["outputs"] = clean_outputs
        run["tokens_in"] = _count(tokens_in, "tokens_in")
        run["tokens_out"] = _count(tokens_out, "tokens_out")
        run["cost_usd"] = _money(cost_usd)
        if cost_kind is not None:
            run["cost_kind"] = _text(cost_kind, "cost_kind")
        if service is not None:
            run["service"] = _text(service, "service")
        self.journal.append(
            actor=actor,
            action="run.finish",
            object_id=run_id,
            details={"status": status, "error_code": error_code},
        )
        from asset_ia.governance.costs import note_overrun

        note_overrun(self, run)
        return dict(run)

    def create_manifest(
        self,
        *,
        actor: str,
        task_id: str,
        as_of: datetime,
        items: list,
        models: list,
        methods: Optional[list] = None,
        skills: Optional[list] = None,
    ) -> str:
        if actor != "orchestrator":
            raise AssetError(PRECONDITION_FAILED, "le manifeste est créé par l'orchestrateur")
        require_id(task_id, "task-")
        pinned = [self._pin(item) for item in items]
        clean_models = [_pair(item, ("name", "role"), "modèle") for item in models]
        clean_methods = [_pair(item, ("method_id", "version"), "méthode") for item in (methods or [])]
        clean_skills = [_pair(item, ("skill_id", "version"), "skill") for item in (skills or [])]
        if not clean_models and not clean_methods:
            raise AssetError(PRECONDITION_FAILED, "manifeste sans modèle ni méthode")
        manifest_id = new_object_id("man-", now=self.clock.now())
        record = {
            "manifest_id": manifest_id,
            "task_id": task_id,
            "as_of": iso_utc(as_of),
            "items": pinned,
            "models": clean_models,
            "methods": clean_methods,
            "skills": clean_skills,
            "created_at": iso_utc(self.clock.now()),
        }
        self.manifests[manifest_id] = record
        self.register_object(
            actor=actor,
            object_id=manifest_id,
            object_type="manifeste",
            data_class="interne",
            provenance={"author": actor},
            version_label="1",
        )
        self.journal.append(
            actor=actor,
            action="manifest.create",
            object_id=manifest_id,
            details={"task_id": task_id, "items": pinned},
        )
        return manifest_id

    def reproduce(self, manifest_id: str) -> list:
        require_id(manifest_id, "man-")
        record = self.manifests.get(manifest_id)
        if record is None:
            raise AssetError(PRECONDITION_FAILED, "manifeste inconnu")
        return [dict(item) for item in record["items"]]

    def record_forecast(
        self,
        *,
        actor: str,
        target: str,
        variable_definition: str,
        horizon_hours: int,
        due_at: datetime,
        prediction_kind: str,
        prediction: dict,
        baseline: dict,
        method_refs: list,
        inputs_manifest_id: str,
        model_info: dict,
        limits: str,
        created_by: str,
    ) -> str:
        if actor not in {"aqe", "source_data"}:
            raise AssetError(PRECONDITION_FAILED, "écriture de prévision non autorisée")
        if prediction_kind not in {"valeur", "intervalle", "probabilite", "signal"}:
            raise AssetError(INPUT_INVALID, "prediction_kind inconnu")
        if not isinstance(baseline, dict) or not baseline:
            raise AssetError(PRECONDITION_FAILED, "prévision sans référence simple")
        made = self.clock.now()
        due = ensure_utc(due_at)
        if due <= made:
            raise AssetError(PRECONDITION_FAILED, "due_at doit être postérieur à l'enregistrement")
        if not isinstance(horizon_hours, int) or isinstance(horizon_hours, bool) or horizon_hours <= 0:
            raise AssetError(INPUT_INVALID, "horizon_hours doit être un entier positif")
        require_id(inputs_manifest_id, "man-")
        if inputs_manifest_id not in self.manifests:
            raise AssetError(PRECONDITION_FAILED, "manifeste inconnu")
        clean_methods = [_pair(item, ("method_id", "version"), "méthode") for item in method_refs]
        if not clean_methods:
            raise AssetError(PRECONDITION_FAILED, "prévision sans méthode")
        if not isinstance(model_info, dict) or not model_info.get("name") or not model_info.get("version"):
            raise AssetError(INPUT_INVALID, "model_info exige un nom et une version")
        forecast_id = new_object_id("fc-", now=made, slug=_slug(target))
        previous = ""
        if self._forecast_order:
            previous = self.forecasts[self._forecast_order[-1]]["row_hash"]
        body = {
            "forecast_id": forecast_id,
            "made_at": iso_utc(made),
            "target": _text(target, "target"),
            "variable_definition": _text(variable_definition, "variable_definition"),
            "horizon_hours": horizon_hours,
            "due_at": iso_utc(due),
            "prediction_kind": prediction_kind,
            "prediction": _quantity(prediction, "prediction"),
            "baseline": _plain(baseline, "baseline"),
            "method_refs": clean_methods,
            "inputs_manifest_id": inputs_manifest_id,
            "model_info": _plain(model_info, "model_info"),
            "limits": _text(limits, "limits"),
            "created_by": _text(created_by, "created_by"),
            "prev_hash": previous,
        }
        record = dict(body)
        record["row_hash"] = fingerprint(body)
        self.forecasts[forecast_id] = record
        self._forecast_order.append(forecast_id)
        self.journal.append(
            actor=actor,
            action="forecast.record",
            object_id=forecast_id,
            details={"due_at": record["due_at"], "prediction_kind": prediction_kind},
        )
        self.register_object(
            actor=actor,
            object_id=forecast_id,
            object_type="prevision",
            data_class="interne",
            provenance={"author": created_by},
            version_label="1",
        )
        return forecast_id

    def amend_forecast(self, forecast_id: str, **_changes: object) -> None:
        require_id(forecast_id, "fc-")
        raise AssetError(PRECONDITION_FAILED, "prévision immuable")

    def verify_forecasts(self) -> None:
        previous = ""
        for forecast_id in self._forecast_order:
            record = self.forecasts[forecast_id]
            if record["prev_hash"] != previous:
                raise AssetError(PRECONDITION_FAILED, "chaîne d'empreintes rompue")
            body = {key: record[key] for key in record if key != "row_hash"}
            if fingerprint(body) != record["row_hash"]:
                raise AssetError(PRECONDITION_FAILED, "empreinte incohérente")
            previous = record["row_hash"]

    def record_outcome(
        self,
        *,
        actor: str,
        forecast_id: str,
        observed_at: datetime,
        observed: dict,
        data_source: dict,
    ) -> dict:
        if actor not in {"aqe", "source_data"}:
            raise AssetError(PRECONDITION_FAILED, "observation non autorisée pour ce composant")
        require_id(forecast_id, "fc-")
        forecast = self.forecasts.get(forecast_id)
        if forecast is None:
            raise AssetError(PRECONDITION_FAILED, "prévision inconnue")
        if forecast_id in self.outcomes:
            raise AssetError(PRECONDITION_FAILED, "observation déjà enregistrée")
        if not isinstance(data_source, dict) or not _nonempty(data_source.get("source")):
            raise AssetError(PRECONDITION_FAILED, "observation sans source")
        source_record = self.sources.get(data_source.get("source"))
        if source_record and source_record.get("is_test") and not self.allow_test_sources:
            raise AssetError(
                PRECONDITION_FAILED,
                "source de test refusée hors environnement de test",
            )
        if data_source.get("revised") is True:
            raise AssetError(PRECONDITION_FAILED, "série révisée refusée (GV-39)")
        as_of = data_source.get("as_of")
        if not _nonempty(as_of):
            raise AssetError(PRECONDITION_FAILED, "as_of de disponibilité obligatoire")
        due = datetime.strptime(forecast["due_at"], "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
        observed_moment = ensure_utc(observed_at)
        if observed_moment < due:
            raise AssetError(PRECONDITION_FAILED, "observation datée avant l'échéance")
        available = _as_of_moment(as_of)
        if available > observed_moment:
            raise AssetError(PRECONDITION_FAILED, "vintage postérieur à l'observation (GV-39)")
        outcome = {
            "forecast_id": forecast_id,
            "observed_at": iso_utc(observed_moment),
            "observed": _quantity(observed, "observed"),
            "data_source": _plain(data_source, "data_source"),
        }
        self.outcomes[forecast_id] = outcome
        self.journal.append(
            actor=actor,
            action="forecast.outcome",
            object_id=forecast_id,
            details={"observed_at": outcome["observed_at"]},
        )
        return dict(outcome)

    def amend_outcome(self, forecast_id: str, **_changes: object) -> None:
        require_id(forecast_id, "fc-")
        raise AssetError(PRECONDITION_FAILED, "observation immuable")

    def record_evaluation(
        self,
        forecast_id: str,
        *,
        evaluation: dict,
        evaluated_with: list,
    ) -> dict:
        require_id(forecast_id, "fc-")
        outcome = self.outcomes.get(forecast_id)
        if outcome is None:
            raise AssetError(PRECONDITION_FAILED, "observation absente")
        if outcome.get("evaluation") is not None:
            raise AssetError(PRECONDITION_FAILED, "évaluation déjà enregistrée")
        outcome["evaluation"] = freeze(evaluation)
        outcome["evaluated_with"] = freeze(evaluated_with)
        self.journal.append(
            actor="aqe",
            action="forecast.evaluate",
            object_id=forecast_id,
            details={"method_id": evaluation.get("method_id")},
        )
        return dict(outcome)

    def register_skill(
        self,
        *,
        actor: str,
        skill_id: str,
        version_label: str,
        purpose: str,
        audience: str,
        path: Path,
        owner: str,
        allowed_tools: Optional[tuple] = None,
        references: Optional[tuple] = None,
        tests: Optional[tuple] = None,
        status: str = "actif",
    ) -> dict:
        require_id(skill_id, "skill.")
        _text(version_label, "version")
        _text(purpose, "purpose")
        _text(owner, "owner")
        if audience not in AUDIENCES:
            raise AssetError(INPUT_INVALID, "audience de skill inconnue")
        key = (skill_id, version_label)
        if key in self.skills:
            raise AssetError(INPUT_INVALID, "version de skill déjà enregistrée")
        if status not in {"actif", "deprecie"}:
            raise AssetError(INPUT_INVALID, "statut de skill inconnu")
        digest = hashlib.sha256(Path(path).read_bytes()).hexdigest()
        if skill_id not in self.objects:
            self.register_object(
                actor=actor,
                object_id=skill_id,
                object_type="skill",
                data_class="interne",
                provenance={"author": owner},
                version_label=version_label,
            )
        else:
            if not can_write(actor, skill_id):
                raise AssetError(PRECONDITION_FAILED, "écriture non autorisée")
            self.objects[skill_id]["version_label"] = version_label
            self.journal.append(
                actor=actor,
                action="skill.version",
                object_id=skill_id,
                details={"version_label": version_label},
            )
        record = {
            "skill_id": skill_id,
            "version_label": version_label,
            "purpose": purpose,
            "audience": audience,
            "allowed_tools": list(allowed_tools or ()),
            "references": list(references or ()),
            "tests": list(tests or ()),
            "owner": owner,
            "status": status,
            "path": str(path),
            "content_hash": digest,
        }
        self.skills[key] = record
        return dict(record)

    def verify_skill(self, skill_id: str, version_label: str) -> None:
        record = self.skills.get((skill_id, version_label))
        if record is None:
            raise AssetError(PRECONDITION_FAILED, "skill inconnu")
        digest = hashlib.sha256(Path(record["path"]).read_bytes()).hexdigest()
        if digest != record["content_hash"]:
            raise AssetError(PRECONDITION_FAILED, "skill modifié sans nouvelle version")

    def register_source(
        self,
        *,
        actor: str,
        source_id: str,
        name: str,
        provider_kind: str,
        tier: int,
        access_method: str,
        auth_required: bool,
        key_ref: Optional[str],
        rate_limit_note: str,
        license_class: str,
        terms_checked_on: date,
        base_url: Optional[str] = None,
        terms_url: Optional[str] = None,
        health_status: Optional[str] = None,
        is_test: bool = False,
    ) -> dict:
        if actor not in SOURCE_ACTORS:
            raise AssetError(PRECONDITION_FAILED, "écriture de source non autorisée")
        if not SOURCE_ID_RE.fullmatch(source_id):
            raise AssetError(INPUT_INVALID, "source_id refusé")
        if source_id in self.sources:
            raise AssetError(INPUT_INVALID, "source déjà enregistrée")
        if provider_kind not in PROVIDER_KINDS:
            raise AssetError(INPUT_INVALID, "provider_kind inconnu")
        if not isinstance(tier, int) or isinstance(tier, bool) or not 1 <= tier <= 5:
            raise AssetError(INPUT_INVALID, "tier hors 1..5")
        if access_method not in ACCESS_METHODS:
            raise AssetError(INPUT_INVALID, "access_method inconnue")
        if license_class not in LICENSE_CLASSES:
            raise AssetError(INPUT_INVALID, "license_class inconnue")
        if health_status is not None and health_status not in HEALTH_STATUSES:
            raise AssetError(INPUT_INVALID, "health_status inconnu")
        if not isinstance(terms_checked_on, date) or isinstance(terms_checked_on, datetime):
            raise AssetError(INPUT_INVALID, "terms_checked_on doit être une date")
        if auth_required and not _nonempty(key_ref):
            raise AssetError(INPUT_INVALID, "key_ref (nom de variable) obligatoire si auth_required")
        if key_ref is not None:
            if not re.fullmatch(r"[A-Z][A-Z0-9_]+", key_ref):
                raise AssetError(INPUT_INVALID, "key_ref doit être un nom de variable")
        record = {
            "source_id": source_id,
            "name": _text(name, "name"),
            "provider_kind": provider_kind,
            "tier": tier,
            "access_method": access_method,
            "base_url": base_url,
            "auth_required": bool(auth_required),
            "key_ref": key_ref,
            "rate_limit_note": _text(rate_limit_note, "rate_limit_note"),
            "license_class": license_class,
            "terms_url": terms_url,
            "terms_checked_on": terms_checked_on.isoformat(),
            "health_status": health_status,
            "last_success_at": None,
            "is_test": bool(is_test),
        }
        self.sources[source_id] = record
        self.journal.append(
            actor=actor,
            action="source.register",
            details={"source_id": source_id, "license_class": license_class},
        )
        return dict(record)

    def get_source(self, source_id: str) -> dict:
        record = self.sources.get(source_id)
        if record is None:
            raise AssetError(PRECONDITION_FAILED, "source inconnue")
        return dict(record)

    def stale_terms(self, *, max_age_days: int = TERMS_MAX_AGE_DAYS) -> list:
        today = self.clock.now().date()
        overdue = []
        for record in self.sources.values():
            checked = date.fromisoformat(record["terms_checked_on"])
            age = (today - checked).days
            if age > max_age_days:
                overdue.append({"source_id": record["source_id"], "age_days": age})
        return overdue

    def record_health(
        self,
        *,
        actor: str,
        source_id: str,
        health_status: str,
    ) -> dict:
        if actor not in {"surveillance", "source_adapter", "source_data"}:
            raise AssetError(PRECONDITION_FAILED, "santé de source non autorisée pour ce composant")
        if health_status not in HEALTH_STATUSES:
            raise AssetError(INPUT_INVALID, "health_status inconnu")
        record = self.sources.get(source_id)
        if record is None:
            raise AssetError(PRECONDITION_FAILED, "source inconnue")
        record["health_status"] = health_status
        if health_status == "ok":
            record["last_success_at"] = iso_utc(self.clock.now())
        self.journal.append(
            actor=actor,
            action="source.health",
            details={"source_id": source_id, "health_status": health_status},
        )
        return dict(record)

    def _provenance(self, provenance: Optional[dict]) -> dict:
        if not isinstance(provenance, dict):
            raise AssetError(PRECONDITION_FAILED, "objet publié sans provenance")
        origin = {}
        for key in ("source_id", "run_id", "author"):
            value = provenance.get(key)
            if isinstance(value, str) and value:
                origin[key] = value
        if not origin:
            raise AssetError(PRECONDITION_FAILED, "objet publié sans provenance")
        if "run_id" in origin:
            require_id(origin["run_id"], "run-")
            if origin["run_id"] not in self.runs or origin["run_id"] not in self.objects:
                raise AssetError(PRECONDITION_FAILED, "exécution de provenance inconnue")
        return origin

    def _link(self, actor: str, from_id: str, to_id: str, relation: str) -> dict:
        require_id(from_id)
        require_id(to_id)
        if relation not in RELATION_TYPES:
            raise AssetError(INPUT_INVALID, f"relation inconnue : {relation}")
        if from_id not in self.objects or to_id not in self.objects:
            raise AssetError(PRECONDITION_FAILED, "objet inconnu")
        self._relation_seq += 1
        record = {
            "relation_id": str(self._relation_seq),
            "from_id": from_id,
            "to_id": to_id,
            "relation": relation,
            "created_by": actor,
            "created_at": iso_utc(self.clock.now()),
        }
        self.relations.append(record)
        self.journal.append(
            actor=actor,
            action="relation.create",
            object_id=from_id,
            details={"to_id": to_id, "relation": relation},
        )
        return dict(record)

    def _pin(self, item: dict) -> dict:
        object_id = require_id(item["id"])
        record = self.objects.get(object_id)
        if record is None:
            raise AssetError(PRECONDITION_FAILED, "objet inconnu")
        version = item.get("version")
        if not version or version != record["version_label"]:
            raise AssetError(PRECONDITION_FAILED, "version non épinglée")
        if item.get("module") != record["module"]:
            raise AssetError(PRECONDITION_FAILED, "module incohérent avec le registre")
        pinned = {"id": object_id, "version": version, "module": record["module"]}
        if item.get("hash"):
            pinned["hash"] = item["hash"]
        return pinned


def _pair(item: object, keys: tuple, label: str) -> dict:
    if not isinstance(item, dict):
        raise AssetError(INPUT_INVALID, f"{label} illisible")
    clean = {}
    for key in keys:
        clean[key] = _text(item.get(key), f"{label}.{key}")
    return clean


def _plain(value: dict, label: str) -> dict:
    frozen = freeze(value)
    reject_floats(frozen, label)
    return frozen


def _as_of_moment(value: object) -> datetime:
    if isinstance(value, datetime):
        return ensure_utc(value)
    if not isinstance(value, str) or not value.endswith("Z"):
        raise AssetError(INPUT_INVALID, "as_of doit être en UTC")
    return datetime.strptime(value, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)


def _nonempty(value: object) -> bool:
    return isinstance(value, str) and bool(value.strip())


def _count(value: Optional[int], label: str) -> Optional[int]:
    if value is None:
        return None
    if isinstance(value, bool) or not isinstance(value, int) or value < 0:
        raise AssetError(INPUT_INVALID, f"{label} doit être un entier positif ou nul")
    return value


def _money(value: Optional[object]) -> Optional[str]:
    if value is None:
        return None
    if isinstance(value, float) or isinstance(value, bool):
        raise AssetError(INPUT_INVALID, "un coût ne peut pas être un flottant")
    try:
        amount = Decimal(value)
    except Exception as error:
        raise AssetError(INPUT_INVALID, "coût illisible") from error
    return format(amount, "f")


def _slug(target: str) -> str:
    cleaned = "".join(character for character in target.lower() if character.isalnum())
    if not cleaned:
        raise AssetError(INPUT_INVALID, "target illisible pour un identifiant")
    return cleaned[:24]
