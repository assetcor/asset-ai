# Rapport — méthode d'extraction dans le paquet

Étape : faire entrer la méthode d'extraction d'un texte stocké dans l'empreinte affichée

Résumé : une méthode d'extraction renseignée entre dans l'empreinte du paquet. L'écran de revue et la citation la montrent. Un chiffre dans cette méthode est refusé à l'affichage. Une extraction absente ne change pas l'empreinte. Une décision qui cite l'empreinte d'avant cette méthode est refusée. Le manuel est extrait en `texte_natif` : l'empreinte de la méthode et celle de la définition changent, et l'écran épinglé a été réécrit. Les communiqués et le glossaire ne stockent pas de texte, donc les six règles ne changent pas. Aucune fiche n'est validée. Aucun résultat chiffré n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/akb/knowledge/retrieve.py`, `src/asset_ia/response/cite.py`, `src/asset_ia/product/hicp_pilot.py`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`. L'écran déposé `notes/revue_file_empreintes_stables_2026-11-25.html` a été réécrit.

Tests ajoutés : une extraction `texte_natif` change l'empreinte, s'affiche à l'écran et dans la citation ; un chiffre est refusé à l'écran ; l'empreinte précédente est périmée. Suite entière : 700 passés. Le corpus réel est aligné sur l'écran épinglé. Validées : aucune.

Critères d'acceptation :

- Méthode d'extraction dans l'empreinte, à l'écran et dans la citation : tenu
- Extraction absente sans effet sur l'empreinte : tenu
- Seules la méthode et la définition IPCH changent d'empreinte : tenu
- Aucune validation : tenu

Pièges traités : le texte du manuel était stocké sans que l'empreinte cite la façon dont il a été lu

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
