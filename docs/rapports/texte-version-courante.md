# Rapport — texte de la version courante dans le paquet

Étape : faire entrer le stockage du texte de la version courante lorsqu'il diffère de la version citée

Résumé : le fait que la version courante stocke ou non son texte entre dans l'empreinte du paquet lorsqu'il n'est pas celui de la version citée. L'écran de revue et la citation le disent alors. Un stockage identique ne change pas le paquet. Un stockage différent le change. Une décision qui cite l'empreinte d'avant cet écart est refusée. Sur le pilote IPCH, chaque preuve cite la version courante. Les huit empreintes restent celles de l'écran déjà épinglé. L'écran n'a pas été réécrit. Aucune fiche n'est validée. Aucun résultat chiffré n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/akb/knowledge/retrieve.py`, `src/asset_ia/response/cite.py`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : un stockage identique laisse le paquet inchangé ; une version courante qui stocke son texte change l'empreinte et s'affiche ; une version courante sans texte, alors que la version citée en a un, change l'empreinte et s'affiche ; l'empreinte sans cet écart est périmée. Suite entière : 752 passés. Le corpus réel est aligné sur l'écran épinglé. Validées : aucune.

Critères d'acceptation :

- Écart de stockage courant dans le paquet, à l'écran et dans la citation : tenu
- Stockage identique absent du paquet : tenu
- Aucune empreinte IPCH ne change : tenu
- Aucune validation : tenu

Pièges traités : la ligne « texte de la version » compare la version citée au document, pas la version courante à la version citée

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
