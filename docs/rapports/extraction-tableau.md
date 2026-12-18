# Rapport — extraction d'un tableau dans le paquet

Étape : faire entrer la méthode d'extraction d'un tableau dans l'empreinte

Résumé : la méthode d'extraction d'un tableau entre dans l'empreinte du paquet. L'écran de revue et la citation la montrent à côté de la légende. Un chiffre dans cette méthode est refusé à l'affichage. Les cellules restent absentes. Une méthode absente ne la fait pas apparaître. Une autre méthode change l'empreinte. Une décision qui cite l'empreinte d'avant cette méthode est refusée. Aucun document du pilote IPCH n'a de tableau. Les huit empreintes restent celles de l'écran déjà épinglé. L'écran n'a pas été réécrit. Aucune fiche n'est validée. Aucun résultat chiffré n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : la méthode déposée s'affiche ; une autre méthode change l'empreinte ; un chiffre dans la méthode est refusé ; une méthode absente retire la ligne ; l'empreinte d'avant est périmée ; les cellules restent absentes. Suite entière : 754 passés. Le corpus réel est aligné sur l'écran épinglé. Validées : aucune.

Critères d'acceptation :

- Méthode du tableau dans le paquet, à l'écran et dans la citation : tenu
- Cellules absentes : tenu
- Aucune empreinte IPCH ne change : tenu
- Aucune validation : tenu

Pièges traités : la ligne « extraction » du document n'est pas celle du tableau

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
