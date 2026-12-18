# Rapport — organisation du document dans le paquet

Étape : faire entrer l'organisation lue sur un document dans l'empreinte affichée

Résumé : une organisation renseignée entre dans l'empreinte du paquet. L'écran de revue et la citation la montrent. Un chiffre dans cette organisation est refusé à l'affichage. Une décision qui cite l'empreinte d'avant cette organisation est refusée. Une organisation absente ne change pas l'empreinte. Le manuel porte Eurostat et le glossaire BCE porte European Central Bank : l'empreinte de la méthode et celle de la définition changent, et l'écran épinglé a été réécrit. Les six règles ne citent pas ces documents et ne changent pas. Aucune fiche n'est validée. Aucun résultat chiffré n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/akb/knowledge/retrieve.py`, `src/asset_ia/response/cite.py`, `src/asset_ia/product/hicp_pilot.py`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`. L'écran déposé `notes/revue_file_empreintes_stables_2026-11-25.html` a été réécrit.

Tests ajoutés : une organisation Eurostat change l'empreinte, s'affiche à l'écran et dans la citation ; un chiffre est refusé à l'écran ; l'empreinte précédente est périmée. Suite entière : 691 passés. Le corpus réel est aligné sur l'écran épinglé. Validées : aucune.

Critères d'acceptation :

- Organisation dans l'empreinte, à l'écran et dans la citation : tenu
- Organisation absente sans effet sur l'empreinte : tenu
- Seules la méthode et la définition IPCH changent d'empreinte : tenu
- Aucune validation : tenu

Pièges traités : recopier l'auteur déjà épinglé sans citer l'organisation lue à part

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
