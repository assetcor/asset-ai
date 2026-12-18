"""Premier produit Research. S9.1–S9.5. L'agent ne tranche pas le thème."""

from asset_ia.product.archive import archive_draft, replay
from asset_ia.product.gaps import inventory, load_theme
from asset_ia.product.parcours_c import run_draft
from asset_ia.product.review_dossier import prepare_dossier

__all__ = [
    "inventory",
    "load_theme",
    "run_draft",
    "prepare_dossier",
    "archive_draft",
    "replay",
]
