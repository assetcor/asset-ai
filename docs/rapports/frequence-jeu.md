# Rapport — fréquence du jeu de données

Étape : faire entrer la fréquence du jeu de données lorsqu'elle n'est plus celle de la série

Résumé : la fréquence enregistrée sur le jeu de données entre dans l'empreinte du paquet lorsqu'elle diffère de la fréquence de la série citée. L'écran de revue et la citation la montrent à côté de la fréquence de la série. Une fréquence vide ou identique ne change pas le paquet sur ce point. Une autre fréquence le change. Un code qui contient un chiffre est refusé. Les observations ne sont pas affichées. Une décision qui cite l'empreinte d'avant cet écart est refusée. Les jeux du pilote IPCH portent encore la fréquence de leur série. Les huit empreintes restent celles de l'écran déjà épinglé. L'écran n'a pas été réécrit. Aucune fiche n'est validée. Aucun résultat chiffré n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/akb/knowledge/retrieve.py`, `src/asset_ia/response/cite.py`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : une fréquence vide laisse le paquet inchangé ; une fréquence différente le change et apparaît à l'écran et dans la citation, sans remplacer la fréquence de la série ; un chiffre dans le code est refusé ; une autre fréquence le change encore ; les observations restent absentes ; le retour à la fréquence de la série retrouve le paquet précédent ; ce paquet est périmé dès que la fréquence du jeu diverge. Suite entière : 770 passés. Le corpus réel est aligné sur l'écran épinglé. Validées : aucune.

Critères d'acceptation :

- Fréquence du jeu différente dans le paquet, à l'écran et dans la citation : tenu
- Fréquence identique ou vide sans effet : tenu
- Chiffre dans le code refusé : tenu
- Observations absentes de l'affichage : tenu
- Aucune empreinte IPCH ne change : tenu
- Aucune validation : tenu

Pièges traités : la fréquence du jeu pouvait s'écarter de celle de la série sans entrer dans le paquet ; le libellé ne se confond pas avec la fréquence de la série

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
