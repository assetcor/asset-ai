# Rapport — version du document dans le paquet

Étape : faire entrer le libellé de version du document cité dans l'empreinte affichée

Résumé : le libellé de version du document cité entre dans l'empreinte du paquet. L'écran de revue et la citation le montrent. L'identifiant généré de cette version n'y entre pas. Une version absente ne change pas l'empreinte. Une décision qui cite l'empreinte d'avant ce libellé est refusée. Le libellé porte son numéro, comme la version de méthode déjà affichée : ce n'est pas un résultat. Les vingt documents cités sont en `v1` : six empreintes changent (la méthode, la définition et les quatre règles de lecture). Les deux règles de thème, sans document de bibliothèque, ne changent pas. L'écran épinglé a été réécrit. Aucune fiche n'est validée. Aucun résultat chiffré n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/akb/knowledge/retrieve.py`, `src/asset_ia/response/cite.py`, `src/asset_ia/product/hicp_pilot.py`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`. L'écran déposé `notes/revue_file_empreintes_stables_2026-11-25.html` a été réécrit.

Tests ajoutés : un libellé `v2` change l'empreinte, s'affiche à l'écran et dans la citation ; l'empreinte précédente est périmée. Suite entière : 694 passés. Le corpus réel est aligné sur l'écran épinglé. Validées : aucune.

Critères d'acceptation :

- Libellé de version du document dans l'empreinte, à l'écran et dans la citation : tenu
- Libellé absent sans effet sur l'empreinte : tenu
- Identifiant généré hors de l'empreinte : tenu
- Six empreintes IPCH changent, deux règles de thème non : tenu
- Aucune validation : tenu

Pièges traités : une nouvelle version de même titre et de même date laissait l'ancre du document inchangée

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
