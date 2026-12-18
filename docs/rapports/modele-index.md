# Rapport — modèle d'index d'un passage dans le paquet

Étape : faire entrer le modèle d'index lu sur un passage dans l'empreinte affichée

Résumé : le modèle d'index d'un passage entre dans l'empreinte du paquet. L'écran de revue et la citation le montrent, chiffres compris, parce que c'est un identifiant. Un modèle absent ne change pas l'empreinte. Un autre modèle la change. Une décision qui cite l'empreinte d'avant ce modèle est refusée. La dimension de l'index n'est pas affichée. Une preuve qui n'est pas un passage ne porte pas de modèle. Aucun passage du pilote IPCH n'a de modèle d'index. Les huit empreintes restent celles de l'écran déjà épinglé. L'écran n'a pas été réécrit. Aucune fiche n'est validée. Aucun résultat chiffré n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/akb/knowledge/retrieve.py`, `src/asset_ia/response/cite.py`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : un modèle change l'empreinte ; un autre modèle, avec un chiffre dans l'identifiant, la change encore ; la dimension n'est pas affichée ; l'empreinte sans modèle est périmée. Suite entière : 721 passés. Le corpus réel est aligné sur l'écran épinglé. Validées : aucune.

Critères d'acceptation :

- Modèle d'index dans l'empreinte, à l'écran et dans la citation : tenu
- Modèle absent sans effet sur l'empreinte : tenu
- Dimension hors de l'écran : tenu
- Aucune empreinte IPCH ne change : tenu
- Aucune validation : tenu

Pièges traités : l'ancre du passage couvre le texte, pas le modèle d'index

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
