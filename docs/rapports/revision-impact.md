# Rapport — analyse d'impact à la révision

Étape : consigner les fiches dépendantes avant qu'une version révisée puisse être validée

Résumé : la nouvelle version porte la liste des fiches qui l'utilisent ou en dépendent. Pour la définition IPCH, cette liste contient la méthode. Les règles qui ne font que la soutenir n'y sont pas. Valider une version révisée sans cette liste est refusé, code KC-15. La fiche reste en revue. Les fiches IPCH du corpus ne sont pas validées.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/store.py`, `tests/test_knowledge_revalidation.py`, `tests/test_hicp_pilot.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : impact égal à la méthode dépendante ; validation sans impact refusée. Séries relues : revalidation, pilote, propagation, AQE, parcours F : 24 passés.

Critères d'acceptation :

- Impact limité aux dépendances : tenu
- KC-15 si l'analyse manque : tenu
- Aucune validation IPCH : tenu

Pièges traités : valider une révision sans dire quelles fiches elle entraîne

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte de l'écran stable

Questions : aucune

Décisions à documenter (ADR) : aucune
