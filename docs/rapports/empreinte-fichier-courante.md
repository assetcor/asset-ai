# Rapport — empreinte du fichier de la version courante dans le paquet

Étape : faire entrer l'empreinte du fichier de la version courante lorsqu'elle diffère de la version citée

Résumé : l'empreinte du fichier de la version courante entre dans l'empreinte du paquet lorsqu'elle n'est pas celle de la version citée. L'écran de revue et la citation la montrent à côté de l'empreinte citée. Une empreinte absente ou identique ne change pas le paquet. Une autre empreinte le change. Une décision qui cite l'empreinte d'avant ce fichier est refusée. Sur le pilote IPCH, chaque preuve cite la version courante. Les huit empreintes restent celles de l'écran déjà épinglé. L'écran n'a pas été réécrit. Aucune fiche n'est validée. Aucun résultat chiffré n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/akb/knowledge/retrieve.py`, `src/asset_ia/response/cite.py`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : une version sans empreinte de fichier laisse le paquet inchangé ; une empreinte le change et s'affiche ; une autre empreinte le change encore ; l'identifiant généré reste absent ; l'empreinte d'avant est périmée. Suite entière : 747 passés. Le corpus réel est aligné sur l'écran épinglé. Validées : aucune.

Critères d'acceptation :

- Empreinte courante dans le paquet, à l'écran et dans la citation : tenu
- Empreinte identique ou absente hors du paquet : tenu
- Aucune empreinte IPCH ne change : tenu
- Aucune validation : tenu

Pièges traités : la ligne « empreinte du fichier » est celle de la version citée, pas celle de la version courante

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
