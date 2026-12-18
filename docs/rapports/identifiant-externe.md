# Rapport — identifiant externe dans le paquet

Étape : faire entrer l'identifiant externe lu sur un document dans l'empreinte affichée

Résumé : un identifiant externe renseigné entre dans l'empreinte du paquet. L'écran de revue et la citation le montrent. Un document sans identifiant externe ne change pas l'empreinte. Une décision qui cite l'empreinte d'avant cet identifiant est refusée. L'identifiant porte ses chiffres, comme le libellé de version et la page : c'est un identifiant, pas un résultat. Le manuel porte un doi, les communiqués et le glossaire une url : six empreintes changent (la méthode, la définition et les quatre règles de lecture). Les deux règles de thème, sans document de bibliothèque, ne changent pas. L'écran épinglé a été réécrit. Aucune fiche n'est validée. Aucun résultat chiffré n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/akb/knowledge/retrieve.py`, `src/asset_ia/response/cite.py`, `src/asset_ia/product/hicp_pilot.py`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`. L'écran déposé `notes/revue_file_empreintes_stables_2026-11-25.html` a été réécrit.

Tests ajoutés : un doi change l'empreinte, s'affiche à l'écran et dans la citation ; l'empreinte précédente est périmée. Suite entière : 697 passés. Le corpus réel est aligné sur l'écran épinglé. Validées : aucune.

Critères d'acceptation :

- Identifiant externe dans l'empreinte, à l'écran et dans la citation : tenu
- Identifiant absent sans effet sur l'empreinte : tenu
- Six empreintes IPCH changent, deux règles de thème non : tenu
- Aucune validation : tenu

Pièges traités : l'ancre du document retenait la source, la date et le titre, pas le doi ni l'url

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
