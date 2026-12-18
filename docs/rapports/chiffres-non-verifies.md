# Rapport — chiffres non vérifiés dans le paquet

Étape : faire entrer la liste des chiffres non vérifiés d'un fichier dans l'empreinte, sans l'afficher

Résumé : une liste non vide de chiffres non vérifiés entre dans l'empreinte du paquet. L'écran de revue et la citation disent seulement que ces chiffres n'ont pas été vérifiés. Les valeurs elles-mêmes ne sont pas affichées. Une liste vide ne change pas l'empreinte. Une autre liste la change. Une décision qui cite l'empreinte d'avant cette liste est refusée. Aucun document du pilote IPCH n'a une telle liste. Les huit empreintes restent celles de l'écran déjà épinglé. L'écran n'a pas été réécrit. Aucune fiche n'est validée. Aucun résultat chiffré n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/akb/knowledge/retrieve.py`, `src/asset_ia/response/cite.py`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : une liste change l'empreinte ; une autre liste la change encore ; les valeurs restent absentes de l'écran et de la citation ; une liste vide laisse l'empreinte inchangée ; l'empreinte d'avant est périmée. Suite entière : 738 passés. Le corpus réel est aligné sur l'écran épinglé. Validées : aucune.

Critères d'acceptation :

- Liste dans l'empreinte, phrase à l'écran et dans la citation : tenu
- Valeurs absentes de l'affichage : tenu
- Aucune empreinte IPCH ne change : tenu
- Aucune validation : tenu

Pièges traités : la vérification positive des chiffres était déjà dans l'empreinte ; les valeurs non vérifiées n'entrent pas dans l'écran

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
