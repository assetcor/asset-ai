"""Validation & Control. Contrôles déterministes ; ne remplace pas la revue humaine."""

from asset_ia.validation.catalog import CONTROLS, CONTROL_IDS
from asset_ia.validation.check import run_check

__all__ = ["run_check", "CONTROLS", "CONTROL_IDS"]
