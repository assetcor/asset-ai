# Rapport — date de vérification dans le paquet

Étape : faire entrer la date de dernière vérification dans l'empreinte affichée

Résumé : cette date entre dans l'empreinte du paquet lorsqu'elle est écrite. L'écran de revue la montrait déjà. La citation la montre maintenant. Une décision qui cite l'empreinte d'avant cette date est refusée. La validation qui écrit la date n'est pas signalée comme un écart de contenu. Les fiches IPCH n'ont pas cette date, donc leurs empreintes ne changent pas. Aucune fiche n'est validée. L'écran épinglé n'est pas réécrit.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/akb/knowledge/retrieve.py`, `src/asset_ia/response/cite.py`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : une date de vérification change l'empreinte, s'affiche à l'écran et dans la citation, et rend l'empreinte précédente périmée. La validation déjà testée ne signale pas un écart de contenu. Suite entière : 678 passés. Le pilote IPCH reste aligné sur l'écran épinglé.

Critères d'acceptation :

- Date de vérification dans l'empreinte, à l'écran et dans la citation : tenu
- Pas de faux écart de contenu après la validation : tenu
- Empreintes IPCH inchangées : tenu
- Aucune validation : tenu

Pièges traités : valider une fiche sans que l'empreinte suivante cite la date écrite

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
