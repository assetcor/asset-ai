# Rapport — langue d'un passage dans le paquet

Étape : faire entrer la langue d'un passage lorsqu'elle diffère de celle du document

Résumé : la langue d'un passage entre dans l'empreinte du paquet lorsqu'elle n'est pas celle du document. L'écran de revue et la citation la montrent à côté de la langue du document. Un chiffre dans cette langue est refusé à l'affichage. Une langue identique ou absente ne change pas le paquet. Une autre langue le change. Une décision qui cite l'empreinte d'avant cette langue est refusée. Sur le pilote IPCH, chaque passage a la langue de son document. Les huit empreintes restent celles de l'écran déjà épinglé. L'écran n'a pas été réécrit. Aucune fiche n'est validée. Aucun résultat chiffré n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/akb/knowledge/retrieve.py`, `src/asset_ia/response/cite.py`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : une langue identique laisse le paquet inchangé ; une autre langue le change et s'affiche ; un chiffre dans la langue est refusé ; l'empreinte sans cette langue est périmée. Suite entière : 753 passés. Le corpus réel est aligné sur l'écran épinglé. Validées : aucune.

Critères d'acceptation :

- Langue distincte dans le paquet, à l'écran et dans la citation : tenu
- Langue identique absente du paquet : tenu
- Aucune empreinte IPCH ne change : tenu
- Aucune validation : tenu

Pièges traités : la ligne « langue du document » est celle du document, pas celle du passage

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
