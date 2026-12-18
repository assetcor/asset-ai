# Rapport — alias lié

Étape : faire entrer les alias d'une fiche liée lorsqu'ils sont posés

Résumé : les alias de la fiche à l'autre bout d'une relation entrent dans l'empreinte du paquet lorsqu'ils sont posés. L'écran de revue et la citation les montrent, triés. Une liste vide ne les compte pas. Un autre alias le change. Un chiffre dans l'alias est refusé. Une valeur qui n'est pas un dictionnaire est refusée. La dépendance non résolue reste non résolue. Une décision qui cite l'empreinte d'avant ces alias est refusée. Chaque fiche IPCH porte déjà l'alias canonique de son titre français et l'alias traduit de son titre anglais. Les quatorze relations les montrent. Les huit empreintes changent. L'écran déposé a été réécrit. Aucune fiche n'est validée. Aucun taux n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/response/cite.py`, `src/asset_ia/product/hicp_pilot.py`, `tests/test_knowledge_review_ui.py`, `tests/test_knowledge_retrieval.py`, `tests/test_hicp_pilot.py`, `docs/produit/vague1-candidates.md`, l'écran `notes/revue_file_empreintes_stables_2026-11-25.html` et `notes/etat_pilote_alias_lie_2026-11-25.json`.

Tests ajoutés : les alias des titres sont dans le paquet et à l'écran ; une liste vide les retire ; un autre alias le change ; deux alias apparaissent dans l'ordre trié, à l'écran et dans la citation, sans résoudre la dépendance ; un chiffre est refusé ; une valeur qui n'est pas un dictionnaire est refusée ; le retour à la liste vide retrouve ce paquet ; le paquet d'avant l'alias ajouté est périmé. Les lectures qui comparent la relation entière incluent les alias des titres. Suite entière : 804 passés. Le corpus réel est aligné sur l'écran réécrit. Validées : aucune.

Critères d'acceptation :

- Alias liés dans le paquet, à l'écran et dans la citation : tenu
- Liste vide sans ces alias : tenu
- Chiffre dans l'alias refusé : tenu
- Valeur illisible refusée : tenu
- Dépendance non résolue conservée : tenu
- Les huit empreintes IPCH mises à jour : tenu
- Aucune validation : tenu

Pièges traités : les alias d'une fiche liée, y compris ceux de ses titres, pouvaient changer sans entrer dans le paquet ; le libellé ne se confond pas avec la ligne d'alias de la fiche elle-même

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
