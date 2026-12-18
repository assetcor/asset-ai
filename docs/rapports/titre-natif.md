# Rapport — titre anglais natif dans le paquet

Étape : faire entrer un titre anglais qui n'est pas une traduction dans l'empreinte affichée

Résumé : un titre anglais qui n'est pas une traduction entre dans l'empreinte du paquet, s'affiche sur l'écran de revue et dans la citation. Une traduction anglaise n'y entre pas par ce drapeau. Une décision qui cite l'empreinte d'avant ce marquage est refusée. Les fiches IPCH ont un titre anglais qui est une traduction, donc leurs empreintes ne changent pas. Aucune fiche n'est validée. L'écran épinglé n'est pas réécrit.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/akb/knowledge/retrieve.py`, `src/asset_ia/response/cite.py`, `contracts/knowledge_item_view.v1.json`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : un drapeau vrai laisse l'empreinte inchangée ; un drapeau faux la change, s'affiche à l'écran et dans la citation, et rend l'empreinte précédente périmée. Suite entière : 674 passés. Le pilote IPCH reste aligné sur l'écran épinglé.

Critères d'acceptation :

- Titre anglais natif dans l'empreinte, à l'écran et dans la citation : tenu
- Traduction ignorée par ce drapeau : tenu
- Empreintes IPCH inchangées : tenu
- Aucune validation : tenu

Pièges traités : présenter comme une traduction un titre anglais qui n'en est pas une

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
