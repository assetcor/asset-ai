# Rapport — passages d'un document cité

Étape : faire entrer les passages d'une version citée par une preuve document

Résumé : les passages rattachés à la version citée par une preuve document entrent dans l'empreinte du paquet. L'écran de revue et la citation montrent la section, la page, la position, le fait que c'est un extrait, et l'empreinte du texte. Le texte lui-même n'est pas affiché. Un titre qui contient un taux n'est pas affiché. Sans passage, l'empreinte ne change pas. Un autre texte change l'empreinte. Une décision qui cite l'empreinte d'avant ces passages est refusée. Six fiches IPCH changent. Les deux règles de thème restent identiques. L'écran épinglé a été réécrit. Aucune fiche n'est validée. Aucun résultat chiffré n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/akb/knowledge/retrieve.py`, `src/asset_ia/response/cite.py`, `src/asset_ia/product/hicp_pilot.py`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`, `notes/revue_file_empreintes_stables_2026-11-25.html`, `notes/etat_pilote_passages_document_2026-11-25.json`.

Tests ajoutés : un document sans passage laisse le paquet inchangé ; un passage le change sans montrer le texte ni l'identifiant généré ; un autre texte le change encore ; un titre qui porte un taux reste hors de l'écran ; l'empreinte d'avant les passages est périmée. Suite entière : 757 passés. Le corpus réel est aligné sur le nouvel écran. Validées : aucune.

Critères d'acceptation :

- Passages de la version citée dans le paquet, à l'écran et dans la citation : tenu
- Texte du passage absent de l'affichage : tenu
- Titre porteur d'un taux absent de l'affichage : tenu
- Six empreintes IPCH mises à jour, deux inchangées : tenu
- Aucune validation : tenu

Pièges traités : la preuve document ne portait pas l'ancre du passage ; le titre « Euro area inflation rate (%), selected aggregates » n'est pas recopié

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
