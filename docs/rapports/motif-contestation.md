# Rapport — motif de contestation dans le paquet

Étape : faire entrer le motif d'une contestation, le motif d'une dépréciation et le remplaçant dans l'empreinte affichée

Résumé : ces trois textes entrent dans l'empreinte du paquet lorsqu'ils sont renseignés. Ils s'affichent sur l'écran de revue et dans la citation. Un chiffre dans ce texte est refusé à l'affichage. Une décision qui cite l'empreinte d'avant le texte est refusée. Le statut écrit par la contestation ou la dépréciation, et le texte qu'elle pose, ne sont pas signalés comme un écart de contenu. Les fiches IPCH n'ont pas ces textes, donc leurs empreintes ne changent pas. Aucune fiche n'est validée. L'écran épinglé n'est pas réécrit.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/akb/knowledge/retrieve.py`, `src/asset_ia/response/cite.py`, `contracts/knowledge_item_view.v1.json`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : un motif de contestation change l'empreinte, s'affiche à l'écran et dans la citation ; un chiffre est refusé à l'écran ; l'empreinte précédente est périmée. La contestation et la dépréciation déjà testées ne signalent pas un écart de contenu. Suite entière : 677 passés. Le pilote IPCH reste aligné sur l'écran épinglé.

Critères d'acceptation :

- Motif et remplaçant dans l'empreinte, à l'écran et dans la citation : tenu
- Chiffre refusé à l'affichage : tenu
- Pas de faux écart de contenu après la décision : tenu
- Empreintes IPCH inchangées : tenu
- Aucune validation : tenu

Pièges traités : contester ou déprécier une fiche sans que l'empreinte suivante cite le motif

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
