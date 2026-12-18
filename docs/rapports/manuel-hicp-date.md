# Rapport — date de parution du manuel IPCH

Étape : lire la date de parution sans la déduire

Résumé : la page produit Eurostat de KS-GQ-24-003 est déposée. Son champ `og:book:release_date` vaut 2024-02-28. La même page dit que le manuscrit a été corrigé en septembre 2024, sans jour. Ce mois n'est pas retenu. Le texte extrait du PDF n'est pas stocké. Aucune fiche n'est validée.

Fichiers créés ou modifiés : `src/asset_ia/product/hicp_manual.py`, `tests/test_hicp_manual.py`, `docs/produit/vague1-candidates.md`, `docs/produit/corpus-manquant.md`. Hors dépôt : `documents/eurostat/KS-GQ-24-003_2026-11-25.html`, `notes/manuel_page_2026-11-25.json`, une ligne ajoutée à `sd/MANIFEST.jsonl`.

Tests ajoutés : `tests/test_hicp_manual.py`, 2 passés

Critères d'acceptation :

- Date lue sur la page produit : tenu, 2024-02-28
- Mois de correction sans jour refusé : tenu
- Texte du PDF stocké : non

Pièges traités : horodatage de page du PDF, mois de correction sans jour

Écarts avec la spécification : le texte natif extrait n'est pas le texte du manuel

Points à vérifier restants : lecture fidèle du PDF ; `expires_on` de la fiche datée

Questions : aucune

Décisions à documenter (ADR) : aucune
