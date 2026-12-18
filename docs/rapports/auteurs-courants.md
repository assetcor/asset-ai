# Rapport — auteurs courants d'un document

Étape : faire entrer les auteurs d'un document lorsqu'ils ne sont plus ceux copiés sur la preuve

Résumé : les auteurs courants d'un document entrent dans l'empreinte du paquet lorsqu'ils diffèrent de ceux cités par la preuve. L'écran de revue et la citation les montrent. Une liste vide ou identique ne change pas l'empreinte sur ce point. Une autre liste la change. Un nom qui contient un chiffre est refusé. Une décision qui cite l'empreinte d'avant cet écart est refusée. Les documents du pilote IPCH n'ont pas d'auteur distinct de la preuve. Les huit empreintes restent celles de l'écran déjà épinglé. L'écran n'a pas été réécrit. Aucune fiche n'est validée. Aucun résultat chiffré n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/akb/knowledge/retrieve.py`, `src/asset_ia/response/cite.py`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : des auteurs identiques à la preuve ne répètent pas la liste ; des auteurs différents la changent et apparaissent à l'écran et dans la citation ; un nom chiffré est refusé ; le retour à la liste citée retrouve l'empreinte précédente ; cette empreinte est périmée dès que les auteurs divergent. Suite entière : 764 passés. Le corpus réel est aligné sur l'écran épinglé. Validées : aucune.

Critères d'acceptation :

- Auteurs courants différents dans le paquet, à l'écran et dans la citation : tenu
- Liste identique sans répétition : tenu
- Chiffre dans un nom refusé : tenu
- Aucune empreinte IPCH ne change : tenu
- Aucune validation : tenu

Pièges traités : les auteurs étaient figés sur la preuve au moment du lien ; une liste déjà citée n'est pas recopiée

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
