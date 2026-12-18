"""Alignement skip parcours K ↔ statut fiche datée produit."""

from asset_ia.product.pilot_e15_status import dated_fiche_parcours_ready, dated_fiche_status


def test_parcours_k_skip_matches_dated_fiche_import_ready():
    block = dated_fiche_status()
    assert dated_fiche_parcours_ready() is block["import_ready"]
    if not block["import_ready"]:
        assert "expires_on" in block["missing_fields"]