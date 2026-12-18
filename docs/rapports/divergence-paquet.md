# Rapport — divergence dans le paquet

Étape : faire entrer une divergence enregistrée dans l'empreinte affichée

Résumé : une divergence enregistrée entre dans l'empreinte du paquet, s'affiche sur l'écran de revue et dans la citation. L'affichage est trié. Une liste vide n'y entre pas. Une décision qui cite l'empreinte d'avant cette divergence est refusée. Les fiches IPCH n'ont pas de divergence, donc leurs empreintes ne changent pas. Aucune fiche n'est validée. L'écran épinglé n'est pas réécrit.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/akb/knowledge/retrieve.py`, `src/asset_ia/response/cite.py`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : deux divergences changent l'empreinte, s'affichent triées à l'écran et dans la citation, et rendent l'empreinte précédente périmée. Suite entière : 672 passés. Le pilote IPCH reste aligné sur l'écran épinglé.

Critères d'acceptation :

- Divergence enregistrée dans l'empreinte, à l'écran et dans la citation : tenu
- Liste vide ignorée : tenu
- Empreintes IPCH inchangées : tenu
- Aucune validation : tenu

Pièges traités : signaler une contradiction que l'empreinte citée ignore

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
