# Rapport — unités d'un tableau dans le paquet

Étape : faire entrer les unités d'un tableau lorsqu'elles s'écartent de celles des colonnes

Résumé : des unités qui ne sont plus celles des colonnes entrent dans l'empreinte du paquet. L'écran de revue et la citation disent seulement qu'elles diffèrent. Les unités elles-mêmes ne sont pas affichées. Des unités identiques aux colonnes ne changent pas l'empreinte. D'autres unités la changent. Une décision qui cite l'empreinte d'avant cet écart est refusée. Aucun document du pilote IPCH n'a de tableau. Les huit empreintes restent celles de l'écran déjà épinglé. L'écran n'a pas été réécrit. Aucune fiche n'est validée. Aucun résultat chiffré n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : des unités alignées laissent le paquet inchangé ; des unités écartées le changent et restent absentes de l'écran et de la citation ; d'autres unités le changent encore ; l'empreinte sans cet écart est périmée. Suite entière : 756 passés. Le corpus réel est aligné sur l'écran épinglé. Validées : aucune.

Critères d'acceptation :

- Écart d'unités dans le paquet, signalé à l'écran et dans la citation : tenu
- Valeurs des unités absentes de l'affichage : tenu
- Aucune empreinte IPCH ne change : tenu
- Aucune validation : tenu

Pièges traités : les unités déjà copiées sur les colonnes ne sont pas répétées ; un écart du dictionnaire d'unités restait invisible

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
