# Rapport — texte d'une version dans le paquet

Étape : faire entrer le stockage du texte d'une version lorsqu'il diffère de celui du document

Résumé : le fait qu'une version stocke ou non son texte entre dans l'empreinte du paquet lorsqu'il n'est pas celui du document. L'écran de revue et la citation le disent alors. Un stockage identique ne change pas l'empreinte. Un stockage différent la change. Une décision qui cite l'empreinte d'avant cet écart est refusée. Sur le pilote IPCH, le document et la version citée disent la même chose. Les huit empreintes restent celles de l'écran déjà épinglé. L'écran n'a pas été réécrit. Aucune fiche n'est validée. Aucun résultat chiffré n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/akb/knowledge/retrieve.py`, `src/asset_ia/response/cite.py`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : un stockage identique laisse l'empreinte inchangée ; une version sans texte alors que le document en a un change l'empreinte et s'affiche ; l'empreinte sans cet écart est périmée. Suite entière : 743 passés. Le corpus réel est aligné sur l'écran épinglé. Validées : aucune.

Critères d'acceptation :

- Écart de stockage dans l'empreinte, à l'écran et dans la citation : tenu
- Stockage identique absent du paquet : tenu
- Aucune empreinte IPCH ne change : tenu
- Aucune validation : tenu

Pièges traités : la ligne « texte du document non stocké » lit le document, pas la version citée

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
