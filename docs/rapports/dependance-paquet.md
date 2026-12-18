# Rapport — dépendance dans le paquet de revue

Étape : faire figurer l'état de la dépendance dans l'empreinte de la méthode

Résumé : le paquet de la méthode IPCH indique que la définition qu'elle utilise n'est pas résolue. Cette mention entre dans l'empreinte. Les sept autres empreintes sont inchangées. Si la définition est validée plus tard, l'empreinte de la méthode change et l'ancienne est refusée. Aucune fiche n'est validée. L'écran épinglé a été réécrit avec cette seule empreinte nouvelle.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/product/hicp_pilot.py`, `tests/test_knowledge_review_ui.py`, `tests/test_hicp_pilot.py`, `docs/produit/vague1-candidates.md`. Hors dépôt : `notes/revue_file_empreintes_stables_2026-11-25.html`, `notes/etat_pilote_dependance_paquet_2026-11-25.json`.

Tests ajoutés : une dépendance non résolue change l'empreinte quand elle devient résolue. Séries relues : revue et pilote, 20 passés. Le corpus réel a été reconstruit : une empreinte changée, les autres identiques, fiches validées aucune, écran épinglé relu avec succès.

Critères d'acceptation :

- Mention « dépendance non résolue » sur la méthode : tenu
- Seule l'empreinte de la méthode change : tenu
- Aucune validation : tenu

Pièges traités : citer une empreinte de méthode qui ignore l'état de sa définition

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
