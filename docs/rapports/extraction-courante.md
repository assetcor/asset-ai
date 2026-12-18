# Rapport — extraction de la version courante dans le paquet

Étape : faire entrer la méthode d'extraction de la version courante lorsqu'elle diffère de la version citée

Résumé : la méthode d'extraction de la version courante entre dans l'empreinte du paquet lorsqu'elle n'est pas celle de la version citée. L'écran de revue et la citation la montrent. Un chiffre dans cette méthode est refusé à l'affichage. Une méthode absente ou identique ne change pas le paquet. Une autre méthode le change. Une décision qui cite l'empreinte d'avant cette méthode est refusée. Sur le pilote IPCH, chaque preuve cite la version courante. Les huit empreintes restent celles de l'écran déjà épinglé. L'écran n'a pas été réécrit. Aucune fiche n'est validée. Aucun résultat chiffré n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/akb/knowledge/retrieve.py`, `src/asset_ia/response/cite.py`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : une version sans méthode laisse le paquet inchangé ; une méthode le change et s'affiche ; un chiffre dans la méthode est refusé ; une autre méthode change encore l'empreinte ; l'empreinte d'avant est périmée. Suite entière : 749 passés. Le corpus réel est aligné sur l'écran épinglé. Validées : aucune.

Critères d'acceptation :

- Méthode courante dans le paquet, à l'écran et dans la citation : tenu
- Chiffre dans la méthode refusé : tenu
- Aucune empreinte IPCH ne change : tenu
- Aucune validation : tenu

Pièges traités : la ligne « extraction » est celle de la version citée, pas celle de la version courante

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
