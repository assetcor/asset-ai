# Rapport — extrait dans le paquet

Étape : faire entrer le fait qu'un passage n'est qu'un extrait dans l'empreinte affichée

Résumé : un passage marqué comme extrait entre dans l'empreinte du paquet. L'écran de revue et la citation le montrent. Un passage qui n'est pas un extrait ne change pas l'empreinte. Une décision qui cite l'empreinte d'avant cette marque est refusée. Les communiqués et le passage du manuel sont des extraits : six empreintes changent (la méthode, la définition et les quatre règles de lecture). Les deux règles de thème, sans passage, ne changent pas. L'écran épinglé a été réécrit. Aucune fiche n'est validée. Aucun résultat chiffré n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/akb/knowledge/retrieve.py`, `src/asset_ia/response/cite.py`, `src/asset_ia/product/hicp_pilot.py`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`. L'écran déposé `notes/revue_file_empreintes_stables_2026-11-25.html` a été réécrit.

Tests ajoutés : un extrait change l'empreinte, s'affiche à l'écran et dans la citation ; l'empreinte précédente est périmée. Suite entière : 696 passés. Le corpus réel est aligné sur l'écran épinglé. Validées : aucune.

Critères d'acceptation :

- Extrait dans l'empreinte, à l'écran et dans la citation : tenu
- Passage intégral sans effet sur l'empreinte : tenu
- Six empreintes IPCH changent, deux règles de thème non : tenu
- Aucune validation : tenu

Pièges traités : un document cité en entier, à côté de son extrait, ne porte pas cette marque

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
