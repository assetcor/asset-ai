# Rapport — heure de décision dans le paquet

Étape : faire entrer l'heure d'une décision dans l'empreinte affichée

Résumé : l'heure d'une décision entre dans l'empreinte du paquet lorsqu'elle est écrite. L'écran de revue et la citation la montrent à l'heure de Paris. Une décision qui cite l'empreinte d'avant cette heure est refusée. La décision qui écrit l'heure n'est pas signalée comme un écart de contenu. Les fiches IPCH n'ont pas encore de décision, donc leurs empreintes ne changent pas. Aucune fiche n'est validée. L'écran épinglé n'est pas réécrit.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/akb/knowledge/retrieve.py`, `src/asset_ia/akb/knowledge/store.py`, `src/asset_ia/response/cite.py`, `contracts/knowledge_item_view.v1.json`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : une heure de décision change l'empreinte, s'affiche à l'heure de Paris à l'écran et dans la citation, et rend l'empreinte précédente périmée. La décision qui l'écrit ne signale pas un écart de contenu. Suite entière : 683 passés. Le pilote IPCH reste aligné sur l'écran épinglé.

Critères d'acceptation :

- Heure de décision dans l'empreinte, à l'écran et dans la citation : tenu
- Affichage à l'heure de Paris : tenu
- Pas de faux écart de contenu après la décision : tenu
- Empreintes IPCH inchangées : tenu
- Aucune validation : tenu

Pièges traités : statuer sur une fiche sans que l'empreinte suivante cite l'heure de la décision

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
