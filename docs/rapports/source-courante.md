# Rapport — source courante d'un document

Étape : faire entrer la source d'un document lorsqu'elle n'est plus celle copiée sur la preuve

Résumé : la source courante d'un document entre dans l'empreinte du paquet lorsqu'elle diffère de celle citée par la preuve. L'écran de revue et la citation la montrent. Une source vide ou identique ne change pas l'empreinte sur ce point. Une autre source la change. L'identifiant peut porter un chiffre, car c'est un identifiant. Une décision qui cite l'empreinte d'avant cet écart est refusée. Les documents du pilote IPCH citent encore leur source d'origine. Les huit empreintes restent celles de l'écran déjà épinglé. L'écran n'a pas été réécrit. Aucune fiche n'est validée. Aucun résultat chiffré n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/akb/knowledge/retrieve.py`, `src/asset_ia/response/cite.py`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : la source citée n'est pas répétée ; une autre source change le paquet et apparaît à l'écran et dans la citation ; un identifiant chiffré est affiché ; le retour à la source citée retrouve l'empreinte précédente ; cette empreinte est périmée dès que la source diverge. Suite entière : 765 passés. Le corpus réel est aligné sur l'écran épinglé. Validées : aucune.

Critères d'acceptation :

- Source courante différente dans le paquet, à l'écran et dans la citation : tenu
- Source identique sans répétition : tenu
- Aucune empreinte IPCH ne change : tenu
- Aucune validation : tenu

Pièges traités : la source était figée sur la preuve au moment du lien ; une source déjà citée n'est pas recopiée

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
