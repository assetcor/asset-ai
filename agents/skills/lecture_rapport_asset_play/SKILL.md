---
name: skill.lecture_rapport_asset_play
description: Lire un rapport Asset Play avec niveaux de preuve, protocole et lecture interdite.
---

# skill.lecture_rapport_asset_play

À utiliser seulement pour lire un rapport AAI déjà déposé.

1. Les chiffres viennent du JSON du rapport, jamais d'un modèle.
2. Niveaux Play : `etabli`, `indicatif`, `non_etabli`. Ce n'est pas un statut `ck.` (GV-14).
3. Lire le champ de lecture interdite. Ne pas en faire une conclusion générale.
4. Protocole et version du rapport sont épinglés. Un objet publié est immuable.
5. Données de joueurs : ne pas extraire vers un fournisseur.
6. Si une définition manque, la chercher par clé `ck.` ; ne pas la recopier ici.
