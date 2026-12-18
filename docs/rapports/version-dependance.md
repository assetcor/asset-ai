# Rapport — version de la définition dans le paquet de la méthode

Étape : faire périmer l'empreinte de la méthode quand la définition est révisée

Résumé : le paquet de la méthode IPCH épingle la version de la définition qu'elle utilise, actuellement v1.0. Réviser la définition change cette version et rend l'empreinte précédente périmée. La méthode reste en revue. Les sept autres empreintes sont inchangées. Aucune fiche n'est validée. L'écran épinglé a été réécrit avec la nouvelle empreinte de la méthode.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/response/cite.py`, `src/asset_ia/product/hicp_pilot.py`, `tests/test_knowledge_review_ui.py`, `tests/test_knowledge_retrieval.py`, `tests/test_hicp_pilot.py`, `docs/produit/vague1-candidates.md`. Hors dépôt : `notes/revue_file_empreintes_stables_2026-11-25.html`, `notes/etat_pilote_version_definition_2026-11-25.json`.

Tests ajoutés : après révision, l'ancienne empreinte de la méthode est refusée. Séries relues : revue, récupération, pilote : 13 passés. Le corpus réel a été reconstruit : une empreinte changée, les autres identiques, fiches validées aucune, écran épinglé relu avec succès.

Critères d'acceptation :

- Version v1.0 épinglée sur la méthode : tenu
- Empreinte précédente refusée après révision : tenu
- Aucune validation : tenu

Pièges traités : garder une empreinte de méthode valable après que la définition a changé de version

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
