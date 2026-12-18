# Rapport — authentification requise dans le paquet

Étape : faire entrer l'authentification exigée par une source dans l'empreinte affichée

Résumé : l'authentification requise entre dans l'empreinte du paquet. L'écran de revue et la citation le montrent. Une source sans authentification ne change pas l'empreinte. Le passage à une authentification requise la change. Une décision qui cite l'empreinte d'avant cette exigence est refusée. Le nom de la variable qui porte le secret n'est pas affiché. Aucune source du pilote IPCH n'exige d'authentification. Les huit empreintes restent celles de l'écran déjà épinglé. L'écran n'a pas été réécrit. Aucune fiche n'est validée. Aucun résultat chiffré n'est affiché. La note de débit du registre n'est pas affichée.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/akb/knowledge/retrieve.py`, `src/asset_ia/response/cite.py`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : une authentification requise change l'empreinte ; son absence la laisse inchangée ; le nom de variable reste absent ; l'empreinte d'avant l'exigence est périmée. Suite entière : 730 passés. Le corpus réel est aligné sur l'écran épinglé. Validées : aucune.

Critères d'acceptation :

- Authentification requise dans l'empreinte, à l'écran et dans la citation : tenu
- Authentification absente sans effet sur l'empreinte : tenu
- Aucune empreinte IPCH ne change : tenu
- Aucune validation : tenu

Pièges traités : l'adresse reste dans l'empreinte ; le nom de la variable secrète n'y entre pas

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
