"""Registre de gouvernance du module 4."""

from asset_ia.governance.guard import authorize_external
from asset_ia.governance.store import Governance

__all__ = ["Governance", "authorize_external"]
