# Rapport — source de test dans le paquet

Étape : faire entrer le marquage de source de test, lu dans le registre, dans l'empreinte affichée

Résumé : une source marquée de test entre dans l'empreinte du paquet. L'écran de revue et la citation le montrent. Une source qui n'est pas de test ne change pas l'empreinte. Le passage à une source de test la change. Une décision qui cite l'empreinte d'avant cette marque est refusée. Le nom de la variable secrète et la note de débit restent absents. Aucune source du pilote IPCH n'est marquée de test. Les huit empreintes restent celles de l'écran déjà épinglé. L'écran n'a pas été réécrit. Aucune fiche n'est validée. Aucun résultat chiffré n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/akb/knowledge/retrieve.py`, `src/asset_ia/response/cite.py`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : une marque de test change l'empreinte ; son absence la laisse inchangée ; le nom de variable et la note de débit restent absents ; l'empreinte d'avant la marque est périmée. Suite entière : 735 passés. Le corpus réel est aligné sur l'écran épinglé. Validées : aucune.

Critères d'acceptation :

- Marque de test dans l'empreinte, à l'écran et dans la citation : tenu
- Marque absente sans effet sur l'empreinte : tenu
- Aucune empreinte IPCH ne change : tenu
- Aucune validation : tenu

Pièges traités : le dernier succès reste dans l'empreinte ; une source réelle n'est pas affichée comme source de test

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
