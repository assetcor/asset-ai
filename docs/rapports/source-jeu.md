# Rapport — source du jeu de données

Étape : faire entrer la source du jeu de données lorsqu'elle n'est plus celle de la série

Résumé : la source enregistrée sur le jeu de données entre dans l'empreinte du paquet lorsqu'elle diffère de la source de la série citée. L'écran de revue et la citation la montrent à côté de la source citée. Une source vide sur le jeu, ou identique à celle de la série, ne change pas le paquet sur ce point. Une autre source le change. Les chiffres de l'identifiant restent affichés. Les champs du registre restent ceux de la source citée. Les observations ne sont pas affichées. Une décision qui cite l'empreinte d'avant cet écart est refusée. Vider la source de la série laisse apparaître celle du jeu. Les jeux du pilote IPCH portent encore la source de leur série. Les huit empreintes restent celles de l'écran déjà épinglé. L'écran n'a pas été réécrit. Aucune fiche n'est validée. Aucun résultat chiffré n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/akb/knowledge/retrieve.py`, `src/asset_ia/response/cite.py`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : une source vide sur le jeu laisse le paquet inchangé ; une source différente le change et apparaît à l'écran et dans la citation, sans devenir la source courante de la série ; une autre source le change encore ; les observations restent absentes ; le retour à la source de la série retrouve le paquet précédent ; ce paquet est périmé dès que la source du jeu diverge. Une série dont la source est vidée montre alors la source du jeu. Suite entière : 773 passés. Le corpus réel est aligné sur l'écran épinglé. Validées : aucune.

Critères d'acceptation :

- Source du jeu différente dans le paquet, à l'écran et dans la citation : tenu
- Source identique ou vide sur le jeu sans effet : tenu
- Chiffres de l'identifiant affichés : tenu
- Observations absentes de l'affichage : tenu
- Aucune empreinte IPCH ne change : tenu
- Aucune validation : tenu

Pièges traités : la source du jeu pouvait s'écarter de celle de la série sans entrer dans le paquet ; le libellé ne se confond pas avec la source courante

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
