# Rapport — version du soutien dans le paquet

Étape : faire entrer la version de la fiche qui soutient dans l'empreinte de la fiche visée

Résumé : la fiche visée épingle maintenant la version de celle qui la soutient, ou qui l'utilise. L'écran de revue et la citation montrent cette version. Changer la version du soutien change l'empreinte de la fiche visée. Une décision qui cite l'empreinte d'avant ce changement est refusée. Le soutien n'est pas renvoyé en revue. Seule l'empreinte de la définition IPCH a changé, et l'écran épinglé a été réécrit. L'empreinte de la méthode et celles des six règles ne changent pas. Aucune fiche n'est validée. Aucun résultat chiffré n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/product/hicp_pilot.py`, `tests/test_knowledge_review_ui.py`, `tests/test_knowledge_retrieval.py`, `docs/produit/vague1-candidates.md`. L'écran déposé `notes/revue_file_empreintes_stables_2026-11-25.html` a été réécrit.

Tests ajoutés : un soutien entrant change l'empreinte de la fiche visée quand sa version change, s'affiche à l'écran et dans la citation, et rend l'empreinte précédente périmée. Le soutien reste candidate et n'entre pas dans la file. Suite entière : 686 passés. Le corpus réel est aligné sur l'écran épinglé. Validées : aucune.

Critères d'acceptation :

- Version du soutien dans l'empreinte, à l'écran et dans la citation : tenu
- Soutien non renvoyé en revue : tenu
- Seule la définition IPCH change d'empreinte : tenu
- Aucune validation : tenu

Pièges traités : lire une fiche soutenue sans que l'empreinte cite la version du soutien

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
