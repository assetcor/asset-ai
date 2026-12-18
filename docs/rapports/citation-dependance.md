# Rapport — dépendance non résolue dans la citation

Étape : dire, dans la citation, qu'une fiche utilisée n'est pas validée

Résumé : la fiche lue et la citation utilisent le même état de dépendance que le paquet de revue. La citation de la méthode IPCH indique qu'elle utilise la définition et que cette dépendance n'est pas résolue. Elle reste marquée non validée. Aucune fiche IPCH n'est validée. L'écran de revue n'est pas réécrit.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/retrieve.py`, `src/asset_ia/response/cite.py`, `tests/test_knowledge_retrieval.py`, `tests/test_hicp_pilot.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : la relation lue porte `resolved` faux ; la citation de la méthode contient « dépendance non résolue » et la clé de la définition. Séries relues : récupération, pilote, citation, revue : 13 passés.

Critères d'acceptation :

- Dépendance non résolue visible dans la citation : tenu
- Même état que le paquet : tenu
- Aucune validation IPCH : tenu

Pièges traités : citer la méthode sans dire que sa définition n'est pas validée

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
