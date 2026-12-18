# Rapport — preuve figée hors candidate

Étape : refuser une preuve ajoutée sur une fiche qui n'est plus candidate

Résumé : une preuve ne s'ajoute que sur une candidate. Une fiche en revue ou validée refuse l'ajout, et le nombre de preuves ne change pas. Une demande de compléments la ramène en candidate, où une preuve peut de nouveau être posée, puis la fiche peut être resoumise. La révision recopie les preuves déjà portées par l'ancienne version. Les fiches IPCH ne sont pas validées. L'écran épinglé n'est pas réécrit. Le message de lecture acceptait déjà la carte enrichie dans le code, mais le schéma la refusait : le schéma décrit maintenant le niveau, le proposant, le relecteur, les contrôles, la porte des sources et l'empreinte du paquet.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/store.py`, `tests/test_knowledge_workflow.py`, `tests/test_kc06.py`, `contracts/knowledge_item_view.v1.json`, `tests/test_knowledge_retrieval.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : preuve refusée en revue, acceptée après complément, refusée après validation. Le message de lecture renvoie la même empreinte que la carte. Suite entière : 647 passés.

Critères d'acceptation :

- Aucune preuve ajoutée hors candidate : tenu
- Complément puis nouvelle preuve : tenu
- Révision conserve les preuves existantes : tenu
- Aucune validation IPCH : tenu
- Message de lecture accepté : tenu

Pièges traités : modifier le paquet affiché en ajoutant une preuve pendant la revue

Écarts avec la spécification : une relation peut encore être ajoutée pendant la revue

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
