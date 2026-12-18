# Rapport — méthode de remplacement dans le paquet

Étape : faire entrer une méthode de remplacement lue sur une méthode dans l'empreinte affichée

Résumé : une méthode de remplacement entre dans l'empreinte du paquet. L'écran de revue et la citation montrent son identifiant et son motif. Un chiffre dans le motif est refusé à l'affichage. L'identifiant peut contenir un chiffre, parce que c'est un code. Une liste vide ne change pas l'empreinte. Une autre méthode de remplacement la change. Une décision qui cite l'empreinte d'avant cette méthode est refusée. La méthode du pilote IPCH n'en déclare aucune. Les huit empreintes restent celles de l'écran déjà épinglé. L'écran n'a pas été réécrit. Aucune fiche n'est validée. Aucun résultat chiffré n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/akb/knowledge/retrieve.py`, `src/asset_ia/response/cite.py`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : une méthode de remplacement change l'empreinte ; une autre la change encore ; un chiffre dans le motif est refusé à l'écran ; l'identifiant s'affiche avec ses chiffres ; l'empreinte sans méthode de remplacement est périmée. Le registre des méthodes est rétabli après le test. Suite entière : 717 passés. Le corpus réel est aligné sur l'écran épinglé. Validées : aucune.

Critères d'acceptation :

- Méthode de remplacement dans l'empreinte, à l'écran et dans la citation : tenu
- Liste vide sans effet sur l'empreinte : tenu
- Aucune empreinte IPCH ne change : tenu
- Aucune validation : tenu

Pièges traités : la version de méthode est déjà dans l'ancre ; une méthode de remplacement peut être ajoutée sans elle

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
