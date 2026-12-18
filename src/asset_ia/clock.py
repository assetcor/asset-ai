"""Horloge UTC et affichage à l'heure de Paris. Guide, invariant 12."""

from __future__ import annotations

from datetime import datetime, timedelta, timezone
from typing import Optional
from zoneinfo import ZoneInfo

from asset_ia.errors import INPUT_INVALID, AssetError

PARIS = ZoneInfo("Europe/Paris")


def ensure_utc(moment: datetime) -> datetime:
    if moment.tzinfo is None:
        raise AssetError(INPUT_INVALID, "horodatage naïf refusé")
    return moment.astimezone(timezone.utc)


def iso_utc(moment: datetime) -> str:
    return ensure_utc(moment).strftime("%Y-%m-%dT%H:%M:%SZ")


def format_paris(moment: datetime) -> str:
    return ensure_utc(moment).astimezone(PARIS).strftime("%Y-%m-%dT%H:%M:%S%z")


class Clock:
    """Horloge injectable. Sans instant fixé, elle lit l'horloge réelle en UTC."""

    def __init__(self, moment: Optional[datetime] = None) -> None:
        self.moment = moment

    def now(self) -> datetime:
        current = self.moment if self.moment is not None else datetime.now(timezone.utc)
        return ensure_utc(current)

    def advance(self, delta: timedelta) -> datetime:
        self.moment = self.now() + delta
        return self.moment
