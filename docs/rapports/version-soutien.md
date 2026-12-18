# Rapport — version soutenue dans le paquet

Étape : faire entrer la version de la fiche visée dans l'empreinte d'une relation de soutien

Résumé : une relation qui ne fait que soutenir épingle maintenant la version de la fiche visée. L'écran de revue et la citation montrent cette version. Changer la version visée change l'empreinte. Une décision qui cite l'empreinte d'avant ce changement est refusée. Les six règles du pilote IPCH soutiennent la définition : leurs empreintes ont changé, et l'écran épinglé a été réécrit. L'empreinte de la méthode et celle de la définition ne changent pas. Aucune fiche n'est validée. Aucun résultat chiffré n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/product/hicp_pilot.py`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`. L'écran déposé `notes/revue_file_empreintes_stables_2026-11-25.html` a été réécrit.

Tests ajoutés : une relation de soutien change d'empreinte quand la version visée change, s'affiche à l'écran et dans la citation, et rend l'empreinte précédente périmée. Suite entière : 685 passés. Le corpus réel est aligné sur l'écran épinglé. Validées : aucune.

Critères d'acceptation :

- Version visée dans l'empreinte, à l'écran et dans la citation : tenu
- Empreinte de la méthode inchangée : tenu
- Écran épinglé réécrit pour les six règles : tenu
- Aucune validation : tenu

Pièges traités : soutenir une fiche sans que l'empreinte cite la version visée

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
