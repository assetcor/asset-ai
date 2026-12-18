# Rapport — checklist retenue dans le paquet

Étape : faire entrer la checklist retenue par une décision dans l'empreinte affichée

Résumé : les cases retenues par une décision entrent dans l'empreinte du paquet. L'écran de revue les montre cochées. La citation dit « cochée » ou « décochée ». Une décision qui cite l'empreinte d'avant ces cases est refusée. La décision qui écrit la checklist n'est pas signalée comme un écart de contenu. Une contestation ou une dépréciation conserve ces cases. Les fiches IPCH n'ont pas encore de checklist retenue, donc leurs empreintes ne changent pas. Aucune fiche n'est validée. L'écran épinglé n'est pas réécrit.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/akb/knowledge/retrieve.py`, `src/asset_ia/akb/knowledge/store.py`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : une case retenue change l'empreinte, s'affiche cochée à l'écran et dans la citation, et rend l'empreinte précédente périmée. La décision qui l'écrit ne signale pas un écart de contenu. Suite entière : 682 passés. Le pilote IPCH reste aligné sur l'écran épinglé.

Critères d'acceptation :

- Checklist retenue dans l'empreinte, à l'écran et dans la citation : tenu
- Pas de faux écart de contenu après la décision : tenu
- Empreintes IPCH inchangées : tenu
- Aucune validation : tenu

Pièges traités : statuer sur une fiche sans que l'empreinte suivante cite les cases retenues

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
