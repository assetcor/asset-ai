# Rapport — confiance d'extraction dans le paquet

Étape : faire entrer la confiance d'extraction d'un texte stocké dans l'empreinte affichée

Résumé : une confiance d'extraction enregistrée entre dans l'empreinte du paquet. L'écran de revue et la citation la montrent. Une confiance absente ne change pas l'empreinte. Une autre confiance change l'empreinte. Une décision qui cite l'empreinte d'avant cette confiance est refusée. Le manuel est lu avec une confiance de un : l'empreinte de la méthode et celle de la définition changent, et l'écran épinglé a été réécrit. Les communiqués et le glossaire ne stockent pas de texte, donc les six règles ne changent pas. Aucune fiche n'est validée. Aucun résultat chiffré n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/akb/knowledge/retrieve.py`, `src/asset_ia/response/cite.py`, `src/asset_ia/product/hicp_pilot.py`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`. L'écran déposé `notes/revue_file_empreintes_stables_2026-11-25.html` a été réécrit.

Tests ajoutés : une confiance de un change l'empreinte ; une confiance d'un demi la change encore ; elle s'affiche à l'écran et dans la citation ; l'empreinte sans confiance est périmée. Suite entière : 702 passés. Le corpus réel est aligné sur l'écran épinglé. Validées : aucune.

Critères d'acceptation :

- Confiance d'extraction dans l'empreinte, à l'écran et dans la citation : tenu
- Confiance absente sans effet sur l'empreinte : tenu
- Seules la méthode et la définition IPCH changent d'empreinte : tenu
- Aucune validation : tenu

Pièges traités : la confiance restait un décimal sur la version du fichier, hors de l'empreinte affichée

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
