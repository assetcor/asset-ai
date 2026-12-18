"""Garde des appels externes. Module 4, section 10.3 et 10.4. GC-07, GC-08."""

from __future__ import annotations

from typing import Sequence

from asset_ia.errors import INPUT_INVALID, OUT_OF_DOMAIN, AssetError

DATA_CLASSES = ("public", "interne", "confidentiel", "donnees_joueurs")


def authorize_external(
    data_classes: Sequence[str],
    *,
    task_requires_internal: bool = False,
    confidential_authorized: bool = False,
    player_data_authorized: bool = False,
) -> None:
    if not data_classes:
        raise AssetError(INPUT_INVALID, "classe de données absente")
    for item in data_classes:
        if item not in DATA_CLASSES:
            raise AssetError(INPUT_INVALID, f"classe de données inconnue : {item}")
        if item == "donnees_joueurs" and not player_data_authorized:
            raise AssetError(
                OUT_OF_DOMAIN,
                "classe donnees_joueurs refusée : aucun envoi vers un fournisseur externe",
            )
        if item == "confidentiel" and not confidential_authorized:
            raise AssetError(
                OUT_OF_DOMAIN,
                "classe confidentiel refusée sans évaluation du fournisseur",
            )
        if item == "interne" and not task_requires_internal:
            raise AssetError(
                OUT_OF_DOMAIN,
                "classe interne refusée : la tâche ne l'exige pas",
            )
