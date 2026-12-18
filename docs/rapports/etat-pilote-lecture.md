# Rapport — lecture des fiches non validées

Étape : refuser de servir la file comme une connaissance validée

Résumé : la recherche par défaut sur « IPCH » ne renvoie aucune fiche. Chaque fiche lue par sa clé porte l'avertissement « non validée ». Six restent en revue, deux règles de thème restent candidates. Rien n'est validé.

Fichiers créés ou modifiés : `src/asset_ia/product/hicp_pilot.py`, `tests/test_hicp_pilot.py`, `docs/produit/vague1-candidates.md`. Hors dépôt : `notes/etat_pilote_lecture_2026-11-25.json`, une ligne ajoutée à `sd/MANIFEST.jsonl`.

Tests ajoutés : assertion dans `test_the_pilot_stays_candidate_and_keeps_the_dated_fiche_out`. Série du fichier : 8 passés.

Critères d'acceptation :

- Recherche par défaut vide : tenu
- Avertissement sur la lecture directe : tenu
- Aucune validation : tenu

Pièges traités : laisser une fiche en revue sortir comme validée

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches

Questions : aucune

Décisions à documenter (ADR) : aucune
