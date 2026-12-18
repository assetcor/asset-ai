# Rapport — première collecte d'un document dans le paquet

Étape : faire entrer la date de première collecte d'un document lorsqu'elle diffère de la version citée

Résumé : la date de première collecte entre dans l'empreinte du paquet lorsqu'elle n'est pas celle de la version citée. L'écran de revue et la citation la montrent à l'heure de Paris, à côté de la collecte de la version. Une date identique ne change pas l'empreinte. Une date différente la change. Une décision qui cite l'empreinte d'avant cette date est refusée. Sur le pilote IPCH, la collecte du document et celle de la version citée sont les mêmes. Les huit empreintes restent celles de l'écran déjà épinglé. L'écran n'a pas été réécrit. Aucune fiche n'est validée. Aucun résultat chiffré n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/akb/knowledge/retrieve.py`, `src/asset_ia/response/cite.py`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : une collecte identique laisse l'empreinte inchangée ; une collecte antérieure la change et s'affiche à l'heure de Paris ; l'instant UTC reste absent ; la collecte de la version reste affichée ; l'empreinte sans cette date est périmée. Suite entière : 742 passés. Le corpus réel est aligné sur l'écran épinglé. Validées : aucune.

Critères d'acceptation :

- Date distincte dans l'empreinte, à l'écran et dans la citation : tenu
- Date identique absente du paquet : tenu
- Aucune empreinte IPCH ne change : tenu
- Aucune validation : tenu

Pièges traités : la date affichée « collecté le » est celle de la version citée, pas celle du document

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
