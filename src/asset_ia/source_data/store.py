"""Source Data. Guide 5.9. Séries hors AKB. Pas d'HTTP. Pas de série reconstituée."""

from __future__ import annotations

from typing import Optional

from asset_ia.akb.knowledge.retrieve import reference_date
from asset_ia.clock import iso_utc
from asset_ia.errors import INPUT_INVALID, PRECONDITION_FAILED, AssetError
from asset_ia.governance.access import can_write
from asset_ia.governance.hashing import fingerprint
from asset_ia.governance.store import Governance
from asset_ia.ids import new_object_id, require_id
from asset_ia.values import reject_floats

FORBIDDEN_TREATMENTS = frozenset({"interpolate", "fill", "impute", "reconstruct"})


class SourceData:
    def __init__(self, governance: Optional[Governance] = None) -> None:
        self.governance = governance or Governance()
        self.datasets = {}
        self.snapshots = {}

    def ingest(self, *, actor: str, **fields) -> dict:
        if actor != "source_data":
            raise AssetError(PRECONDITION_FAILED, "seule source_data ingère une série")
        source_id = fields.get("source_id")
        series_ref = fields.get("series_ref")
        unit = fields.get("unit")
        if not isinstance(source_id, str) or not source_id.strip():
            raise AssetError(INPUT_INVALID, "source_id obligatoire")
        if source_id not in self.governance.sources:
            raise AssetError(PRECONDITION_FAILED, "source absente du registre gov_sources")
        if not isinstance(series_ref, str) or not series_ref.strip():
            raise AssetError(INPUT_INVALID, "series_ref obligatoire")
        if not isinstance(unit, str) or not unit.strip():
            raise AssetError(INPUT_INVALID, "unité obligatoire (jamais de série sans unité)")
        observations = fields.get("observations")
        if observations is None:
            raise AssetError(
                PRECONDITION_FAILED,
                "récupération HTTP non branchée : fournir un instantané local",
            )
        if not isinstance(observations, list) or not observations:
            raise AssetError(INPUT_INVALID, "observations obligatoires")
        reject_floats(observations, "observations")
        quality = fields.get("quality") or {"gaps": [], "breaks": [], "treatments": []}
        if not isinstance(quality, dict):
            raise AssetError(INPUT_INVALID, "quality illisible")
        treatments = quality.get("treatments") or []
        if any(item in FORBIDDEN_TREATMENTS for item in treatments):
            raise AssetError(
                PRECONDITION_FAILED,
                "série reconstituée refusée (pas d'interpolation ni de comblement)",
            )
        as_of = fields.get("as_of")
        if not as_of:
            raise AssetError(INPUT_INVALID, "as_of (date de disponibilité, T-04) obligatoire")
        reference_date(as_of)
        clean = []
        gaps = list(quality.get("gaps") or [])
        for index, row in enumerate(observations):
            if not isinstance(row, dict) or not row.get("period"):
                raise AssetError(INPUT_INVALID, f"observations[{index}] sans période")
            reference_date(row["period"])
            value = row.get("value")
            if value is None:
                if row["period"] not in gaps:
                    gaps.append(row["period"])
            elif not isinstance(value, str) or not value.strip():
                raise AssetError(INPUT_INVALID, f"observations[{index}] valeur illisible")
            clean.append({"period": row["period"], "value": value})
        quality = {
            "gaps": gaps,
            "breaks": list(quality.get("breaks") or []),
            "treatments": list(treatments),
        }
        dataset = self._dataset(
            actor=actor,
            source_id=source_id,
            series_ref=series_ref.strip(),
            frequency=fields.get("frequency"),
            unit=unit.strip(),
            currency=fields.get("currency"),
        )
        as_of_text = str(as_of)
        if not as_of_text.endswith("Z"):
            raise AssetError(INPUT_INVALID, "as_of doit être en UTC")
        body = {
            "dataset_id": dataset["dataset_id"],
            "as_of": as_of_text,
            "observations": clean,
            "quality": quality,
        }
        digest = fingerprint(body)
        for existing in self.snapshots.values():
            if existing["dataset_id"] != dataset["dataset_id"] or existing["as_of"] != as_of_text:
                continue
            if existing["content_hash"] == digest:
                return dict(existing)
            raise AssetError(
                PRECONDITION_FAILED,
                "révision au même millésime refusée : pas de donnée révisée pour simuler le passé",
            )
        snapshot_id = new_object_id("sds-", now=self.governance.clock.now())
        if not can_write(actor, snapshot_id):
            raise AssetError(PRECONDITION_FAILED, "écriture non autorisée")
        retrieved_at = iso_utc(self.governance.clock.now())
        self.governance.register_object(
            actor=actor,
            object_id=snapshot_id,
            object_type="sd_snapshot",
            data_class="interne",
            provenance={"source_id": source_id},
            version_label="1",
        )
        record = {
            "snapshot_id": snapshot_id,
            "dataset_id": dataset["dataset_id"],
            "source_id": source_id,
            "series_ref": dataset["series_ref"],
            "frequency": dataset["frequency"],
            "unit": dataset["unit"],
            "currency": dataset["currency"],
            "as_of": body["as_of"],
            "retrieved_at": retrieved_at,
            "content_hash": digest,
            "observations": clean,
            "quality": quality,
        }
        self.snapshots[snapshot_id] = record
        self.governance.journal.append(
            actor=actor,
            action="sourcedata.snapshot",
            object_id=snapshot_id,
            details={"dataset_id": dataset["dataset_id"], "hash": digest},
        )
        return dict(record)

    def get_snapshot(self, snapshot_id: str) -> dict:
        require_id(snapshot_id, "sds-")
        record = self.snapshots.get(snapshot_id)
        if record is None:
            raise AssetError(PRECONDITION_FAILED, "instantané inconnu")
        return dict(record)

    def restore_deposited(self, *, actor: str, record: dict) -> dict:
        if actor != "source_data":
            raise AssetError(PRECONDITION_FAILED, "seule source_data restaure un instantané")
        if not isinstance(record, dict):
            raise AssetError(INPUT_INVALID, "instantané déposé illisible")
        snapshot_id = require_id(str(record.get("snapshot_id") or ""), "sds-")
        dataset_id = require_id(str(record.get("dataset_id") or ""), "sdd-")
        source_id = record.get("source_id")
        if source_id not in self.governance.sources:
            raise AssetError(PRECONDITION_FAILED, "source absente du registre gov_sources")
        observations = record.get("observations")
        quality = record.get("quality")
        if not isinstance(observations, list) or not isinstance(quality, dict):
            raise AssetError(INPUT_INVALID, "instantané déposé incomplet")
        body = {
            "dataset_id": dataset_id,
            "as_of": record.get("as_of"),
            "observations": observations,
            "quality": quality,
        }
        digest = fingerprint(body)
        if digest != record.get("content_hash"):
            raise AssetError(PRECONDITION_FAILED, "empreinte de l'instantané déposé différente")
        existing = self.snapshots.get(snapshot_id)
        if existing is not None:
            if existing["content_hash"] != digest:
                raise AssetError(PRECONDITION_FAILED, "instantané déposé déjà présent avec une autre empreinte")
            return dict(existing)
        dataset = self.datasets.get(dataset_id)
        if dataset is None:
            self.governance.register_object(
                actor=actor,
                object_id=dataset_id,
                object_type="sd_dataset",
                data_class="interne",
                provenance={"source_id": source_id},
                version_label="1",
            )
            dataset = {
                "dataset_id": dataset_id,
                "source_id": source_id,
                "series_ref": record.get("series_ref"),
                "frequency": record.get("frequency"),
                "unit": record.get("unit"),
                "currency": record.get("currency"),
            }
            self.datasets[dataset_id] = dataset
        elif dataset["series_ref"] != record.get("series_ref") or dataset["unit"] != record.get("unit"):
            raise AssetError(PRECONDITION_FAILED, "jeu déposé différent de celui déjà enregistré")
        self.governance.register_object(
            actor=actor,
            object_id=snapshot_id,
            object_type="sd_snapshot",
            data_class="interne",
            provenance={"source_id": source_id},
            version_label="1",
        )
        stored = dict(record)
        stored["content_hash"] = digest
        self.snapshots[snapshot_id] = stored
        self.governance.journal.append(
            actor=actor,
            action="sourcedata.restore",
            object_id=snapshot_id,
            details={"dataset_id": dataset_id, "hash": digest},
        )
        return dict(stored)

    def _dataset(self, *, actor, source_id, series_ref, frequency, unit, currency) -> dict:
        for item in self.datasets.values():
            if item["source_id"] == source_id and item["series_ref"] == series_ref:
                if item["unit"] != unit:
                    raise AssetError(PRECONDITION_FAILED, "unité distincte pour la même série")
                return item
        dataset_id = new_object_id("sdd-", now=self.governance.clock.now())
        if not can_write(actor, dataset_id):
            raise AssetError(PRECONDITION_FAILED, "écriture non autorisée")
        self.governance.register_object(
            actor=actor,
            object_id=dataset_id,
            object_type="sd_dataset",
            data_class="interne",
            provenance={"source_id": source_id},
            version_label="1",
        )
        record = {
            "dataset_id": dataset_id,
            "source_id": source_id,
            "series_ref": series_ref,
            "frequency": frequency,
            "unit": unit,
            "currency": currency,
        }
        self.datasets[dataset_id] = record
        return record
