# Rapport — licence restrictive dans le paquet

Étape : faire entrer une licence plus restrictive que la licence libre dans l'empreinte affichée

Résumé : une licence autre que `libre` entre dans l'empreinte du paquet. L'écran de revue et la citation la montrent. Un chiffre dans cette licence est refusé à l'affichage. Une décision qui cite l'empreinte d'avant cette licence est refusée. La licence libre ne change pas l'empreinte. Le glossaire BCE de la définition est `public_protege` : seule l'empreinte de la définition a changé, et l'écran épinglé a été réécrit. L'empreinte de la méthode et celles des six règles ne changent pas. Aucune fiche n'est validée. Aucun résultat chiffré n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/akb/knowledge/retrieve.py`, `src/asset_ia/response/cite.py`, `src/asset_ia/product/hicp_pilot.py`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`. L'écran déposé `notes/revue_file_empreintes_stables_2026-11-25.html` a été réécrit.

Tests ajoutés : une licence `public_protege` change l'empreinte, s'affiche à l'écran et dans la citation ; un chiffre est refusé à l'écran ; l'empreinte précédente est périmée. Suite entière : 689 passés. Le corpus réel est aligné sur l'écran épinglé. Validées : aucune.

Critères d'acceptation :

- Licence restrictive dans l'empreinte, à l'écran et dans la citation : tenu
- Licence libre sans effet sur l'empreinte : tenu
- Seule la définition IPCH change d'empreinte : tenu
- Aucune validation : tenu

Pièges traités : relire le glossaire BCE sans que l'empreinte cite sa licence

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
