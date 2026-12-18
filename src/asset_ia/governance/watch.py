"""Battements et alertes d'absence. Module 4, section 8. T-GV-12, GC-16.

Le canal d'alerte V1 est le journal d'incidents (ADR-0015).
Les alertes sont journalisées. Elles ne sont pas envoyées par e-mail.
"""

from __future__ import annotations

from datetime import datetime, timedelta
from typing import Optional

from asset_ia.clock import iso_utc
from asset_ia.errors import INPUT_INVALID, PRECONDITION_FAILED, AssetError
from asset_ia.governance.store import TERMS_MAX_AGE_DAYS, Governance

SCHEDULES = {
    "hash_chain_verify": timedelta(days=1),
    "object_reconciliation": timedelta(days=1),
    "source_health": timedelta(days=1),
    "api_terms_check": timedelta(days=30),
    "occupancy": timedelta(days=1),
    "keep_alive": timedelta(days=7),
    "weekly_play_report": timedelta(days=7),
    "btc24h_loop": timedelta(hours=24),
    "knowledge_revalidation": timedelta(days=1),
}


class Watch:
    def __init__(self, governance: Governance, schedules: Optional[dict] = None) -> None:
        self.governance = governance
        self.schedules = dict(schedules or SCHEDULES)
        self.alerts = []

    def beat(self, task: str, *, items_processed: int, note: str) -> dict:
        if task not in self.schedules:
            raise AssetError(INPUT_INVALID, f"tâche planifiée inconnue : {task}")
        if not isinstance(items_processed, int) or isinstance(items_processed, bool) or items_processed < 0:
            raise AssetError(INPUT_INVALID, "items_processed doit être un entier positif ou nul")
        event = self.governance.journal.append(
            actor="surveillance",
            action="task.heartbeat",
            details={"task": task, "items_processed": items_processed, "note": note},
        )
        return event

    def last_beat(self, task: str) -> Optional[datetime]:
        latest = None
        for event in self.governance.journal.events:
            if event["action"] != "task.heartbeat":
                continue
            if event["details"].get("task") != task:
                continue
            latest = datetime.strptime(event["occurred_at"], "%Y-%m-%dT%H:%M:%SZ")
        if latest is None:
            return None
        from datetime import timezone

        return latest.replace(tzinfo=timezone.utc)

    def missing(self) -> list:
        now = self.governance.clock.now()
        absent = []
        for task, interval in self.schedules.items():
            last = self.last_beat(task)
            if last is None or now - last > interval:
                absent.append(task)
        return absent

    def raise_missing_alerts(self) -> list:
        raised = []
        for task in self.missing():
            alert = {
                "kind": "missing_heartbeat",
                "task": task,
                "code": PRECONDITION_FAILED,
                "at": iso_utc(self.governance.clock.now()),
            }
            self.alerts.append(alert)
            self.governance.journal.append(
                actor="surveillance",
                action="alert.missing_heartbeat",
                details={"task": task, "code": PRECONDITION_FAILED},
            )
            from asset_ia.ops.incidents import open_incident

            open_incident(
                self.governance,
                kind="missing_heartbeat",
                cause=f"tâche planifiée arrêtée : {task}",
                effect="diagnostic dans la journée",
            )
            raised.append(alert)
        return raised

    def raise_stale_terms_alerts(self, *, max_age_days: int = TERMS_MAX_AGE_DAYS) -> list:
        raised = []
        for item in self.governance.stale_terms(max_age_days=max_age_days):
            alert = {
                "kind": "stale_terms",
                "source_id": item["source_id"],
                "age_days": item["age_days"],
                "code": PRECONDITION_FAILED,
                "at": iso_utc(self.governance.clock.now()),
            }
            self.alerts.append(alert)
            self.governance.journal.append(
                actor="surveillance",
                action="alert.stale_terms",
                details=item,
            )
            raised.append(alert)
        return raised

    def run_hash_chain_verify(self) -> dict:
        try:
            self.governance.journal.verify()
        except AssetError as error:
            alert = {
                "kind": "journal_broken",
                "task": "hash_chain_verify",
                "code": error.code,
                "at": iso_utc(self.governance.clock.now()),
            }
            self.alerts.append(alert)
            from asset_ia.ops.incidents import open_incident

            open_incident(
                self.governance,
                kind="journal_broken",
                cause=error.cause,
                effect="journal non fiable ; écritures arrêtées",
            )
            raise
        return self.beat(
            "hash_chain_verify",
            items_processed=len(self.governance.journal.events),
            note="chaine valide",
        )

    def run_terms_check(self) -> dict:
        stale = self.raise_stale_terms_alerts()
        return self.beat("api_terms_check", items_processed=len(stale), note="relecture des conditions")

    def run_knowledge_metrics(self, knowledge) -> dict:
        if knowledge is None:
            raise AssetError(PRECONDITION_FAILED, "Core Knowledge absent pour la surveillance")
        from asset_ia.akb.knowledge.metrics import snapshot as knowledge_snapshot
        from asset_ia.akb.knowledge.surveillance import scan_expiries_with_current_packets

        expired = scan_expiries_with_current_packets(knowledge)
        snap = knowledge_snapshot(knowledge)
        details = {
            "revalidation_open": snap["revalidation_open"],
            "review_backlog": snap["review_backlog"],
            "revalidation_queue": snap["revalidation_queue"],
        }
        if expired:
            details["expiration_enqueued"] = [
                {
                    "item_id": row["item_id"],
                    "queue_id": row["queue_id"],
                    "trigger": row["trigger"],
                    "packet_hash": row["packet_hash"],
                }
                for row in expired
            ]
        self.governance.journal.append(
            actor="surveillance",
            action="knowledge.metrics.snapshot",
            details=details,
        )
        if snap["revalidation_open"] > 0:
            self.governance.journal.append(
                actor="surveillance",
                action="alert.knowledge_revalidation_open",
                details={
                    "revalidation_open": snap["revalidation_open"],
                    "revalidation_queue": snap["revalidation_queue"],
                },
            )
        return self.beat(
            "knowledge_revalidation",
            items_processed=snap["revalidation_open"],
            note=f"arriéré revue {snap['review_backlog']}",
        )
