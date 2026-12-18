# Rapport — définition avant la méthode dans la file

Étape : afficher une fiche avant celle qui l'utilise

Résumé : la définition IPCH est maintenant avant la méthode dans la file. Les quatre règles en revue restent devant, parce qu'elles ne font que soutenir la définition. Les deux règles de thème restent candidates, après la file en revue. Les huit empreintes du corpus réel sont inchangées. Aucune fiche n'est validée. L'écran épinglé n'est pas réécrit. Un écran du nouvel ordre est déposé à côté.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `tests/test_knowledge_review_ui.py`, `tests/test_hicp_pilot.py`, `docs/produit/vague1-candidates.md`. Hors dépôt : `notes/revue_file_ordre_dependances_2026-11-25.html`, `notes/etat_pilote_ordre_dependances_2026-11-25.json`.

Tests ajoutés : une définition utilisée est listée avant la méthode. Séries relues : revue, pilote, revalidation : 24 passés. Le corpus réel a été reconstruit : ordre corrigé, empreintes identiques, fiches validées aucune.

Critères d'acceptation :

- Définition avant la méthode : tenu
- Empreintes épinglées inchangées : tenu
- Aucune validation : tenu

Pièges traités : proposer la méthode avant la définition dont elle dépend

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
