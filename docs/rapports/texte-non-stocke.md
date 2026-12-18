# Rapport — texte de document non stocké dans le paquet

Étape : faire entrer l'absence de texte stocké d'un document dans l'empreinte affichée

Résumé : un document dont le texte n'est pas stocké entre dans l'empreinte du paquet. L'écran de revue et la citation le montrent par « texte du document non stocké ». Un document dont le texte est stocké ne change pas l'empreinte. Une décision qui cite l'empreinte d'avant cette absence est refusée. Les communiqués Eurostat et le glossaire BCE sont dans ce cas : six empreintes changent (la méthode, la définition et les quatre règles de lecture). Les deux règles de thème, sans document de bibliothèque, ne changent pas. L'écran épinglé a été réécrit. Aucune fiche n'est validée. Aucun résultat chiffré n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/akb/knowledge/retrieve.py`, `src/asset_ia/response/cite.py`, `src/asset_ia/product/hicp_pilot.py`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`. L'écran déposé `notes/revue_file_empreintes_stables_2026-11-25.html` a été réécrit.

Tests ajoutés : un document dont le texte n'est pas stocké change l'empreinte, s'affiche à l'écran et dans la citation ; l'empreinte précédente est périmée. Suite entière : 690 passés. Le corpus réel est aligné sur l'écran épinglé. Validées : aucune.

Critères d'acceptation :

- Texte non stocké dans l'empreinte, à l'écran et dans la citation : tenu
- Texte stocké sans effet sur l'empreinte : tenu
- Six empreintes IPCH changent, deux règles de thème non : tenu
- Aucune validation : tenu

Pièges traités : un extrait de passage reste une preuve même quand le document parent ne stocke pas sa page

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
