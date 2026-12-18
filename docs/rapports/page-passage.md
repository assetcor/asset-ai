# Rapport — page d'un passage dans le paquet

Étape : faire entrer la page lue sur un passage dans l'empreinte affichée

Résumé : la page d'un passage entre dans l'empreinte du paquet. L'écran de revue et la citation la montrent. Une page absente ne change pas l'empreinte. Un intervalle de pages distinct d'une page seule change l'empreinte. Une décision qui cite l'empreinte d'avant cette page est refusée. Le numéro de page est la page bibliographique, pas un résultat. Seul le passage 8.6.3 du manuel porte une page, la page 279 : seule l'empreinte de la méthode change, et l'écran épinglé a été réécrit. L'empreinte de la définition et celles des six règles ne changent pas. Aucune fiche n'est validée. Aucun résultat chiffré n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/akb/knowledge/retrieve.py`, `src/asset_ia/response/cite.py`, `src/asset_ia/product/hicp_pilot.py`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`. L'écran déposé `notes/revue_file_empreintes_stables_2026-11-25.html` a été réécrit.

Tests ajoutés : une page change l'empreinte ; un intervalle la change encore ; la page s'affiche à l'écran et dans la citation ; l'empreinte sans page est périmée. Suite entière : 695 passés. Le corpus réel est aligné sur l'écran épinglé. Validées : aucune.

Critères d'acceptation :

- Page du passage dans l'empreinte, à l'écran et dans la citation : tenu
- Page absente sans effet sur l'empreinte : tenu
- Seule la méthode IPCH change d'empreinte : tenu
- Aucune validation : tenu

Pièges traités : l'ancre du passage retenait la section et le texte, pas la page

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
