# Rapport — empreinte du fichier stocké dans le paquet

Étape : faire entrer l'empreinte du fichier dont le texte est stocké dans l'empreinte affichée

Résumé : l'empreinte du fichier stocké entre dans l'empreinte du paquet. L'écran de revue et la citation la montrent. Un fichier sans empreinte ne change pas l'empreinte du paquet. Une décision qui cite l'empreinte d'avant ce fichier est refusée. Le manuel a une empreinte de fichier : l'empreinte de la méthode et celle de la définition changent, et l'écran épinglé a été réécrit. Les communiqués et le glossaire ne stockent pas de fichier, donc les six règles ne changent pas. Aucune fiche n'est validée. Aucun résultat chiffré n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/akb/knowledge/retrieve.py`, `src/asset_ia/response/cite.py`, `src/asset_ia/product/hicp_pilot.py`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`. L'écran déposé `notes/revue_file_empreintes_stables_2026-11-25.html` a été réécrit.

Tests ajoutés : une empreinte de fichier change l'empreinte du paquet, s'affiche à l'écran et dans la citation ; l'empreinte précédente est périmée. Suite entière : 701 passés. Le corpus réel est aligné sur l'écran épinglé. Validées : aucune.

Critères d'acceptation :

- Empreinte du fichier dans le paquet, à l'écran et dans la citation : tenu
- Fichier sans empreinte sans effet sur le paquet : tenu
- Seules la méthode et la définition IPCH changent d'empreinte : tenu
- Aucune validation : tenu

Pièges traités : l'ancre du passage retenait l'extrait, pas le fichier dont il est tiré

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
