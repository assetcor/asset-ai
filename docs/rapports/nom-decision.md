# Rapport — nom de décision dans le paquet

Étape : faire entrer le nom d'une décision dans l'empreinte affichée

Résumé : le nom d'une décision entre dans l'empreinte du paquet lorsqu'il est écrit. L'écran de revue et la citation le montrent. Un chiffre dans ce nom est refusé à l'affichage. Une décision qui cite l'empreinte d'avant ce nom est refusée. La décision qui écrit le nom n'est pas signalée comme un écart de contenu. Un complément redevient candidate, et l'empreinte dit quand même que la décision était un complément. Les fiches IPCH n'ont pas encore de décision, donc leurs empreintes ne changent pas. Aucune fiche n'est validée. L'écran épinglé n'est pas réécrit.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/akb/knowledge/retrieve.py`, `src/asset_ia/akb/knowledge/store.py`, `src/asset_ia/response/cite.py`, `contracts/knowledge_item_view.v1.json`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : un complément change l'empreinte, s'affiche à l'écran et dans la citation ; un chiffre est refusé à l'écran ; l'empreinte précédente est périmée. La décision qui écrit le nom ne signale pas un écart de contenu. Suite entière : 684 passés. Le pilote IPCH reste aligné sur l'écran épinglé.

Critères d'acceptation :

- Nom de décision dans l'empreinte, à l'écran et dans la citation : tenu
- Chiffre refusé à l'affichage : tenu
- Pas de faux écart de contenu après la décision : tenu
- Empreintes IPCH inchangées : tenu
- Aucune validation : tenu

Pièges traités : renvoyer une fiche en candidate sans que l'empreinte dise que la décision était un complément

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
