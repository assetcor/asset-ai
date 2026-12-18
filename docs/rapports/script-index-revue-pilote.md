# Rapport — script et indicateurs index de revue

Étape : sortir `review_packets` pour le relecteur via indicateurs 7.6 et script CLI

Résumé : `collect(..., pilot_corpus_root=…)` inclut `review_packets` dans `pilot_hicp`. Le script `scripts/pilot_review_index.py` reconstruit le pilote et imprime JSON (`review_packets`, `in_review`) avec `ASSET_IA_CORPUS_ROOT`. La procédure est décrite dans `corpus-manquant.md`. Aucune décision n'est envoyée. Les huit empreintes déposées restent tant que `expires_on` est null.

Fichiers créés ou modifiés : `src/asset_ia/ops/indicators.py`, `scripts/pilot_review_index.py`, `docs/produit/corpus-manquant.md`, `tests/test_p76_indicators.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : le bloc indicateur pilote porte `review_packets`. Suite entière : 858 passés, 1 ignoré. Validées : aucune.

Critères d'acceptation :

- Index dans indicateurs opt-in : tenu
- Script sans effet sur le dépôt : tenu
- Documentation relecteur : tenu
- Aucune validation pilote : tenu

Pièges traités : l'index n'était pas extractible hors Python ad hoc

Écarts avec la spécification : aucun

Points à vérifier restants : décisions humaines sur les six fiches ; `expires_on` si besoin

Questions : aucune

Décisions à documenter (ADR) : aucune