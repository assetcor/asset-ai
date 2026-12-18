# Rapport — empreinte du texte extrait dans le paquet

Étape : faire entrer l'empreinte du texte extrait d'une version de document dans le paquet affiché

Résumé : l'empreinte du texte extrait entre dans l'empreinte du paquet. L'écran de revue et la citation montrent cette empreinte, pas le texte. Un texte absent ne change pas l'empreinte. Un autre texte la change. Une décision qui cite l'empreinte d'avant ce texte est refusée. Le manuel IPCH est le seul document dont le texte est stocké. Son empreinte apparaît deux fois, sur la définition et sur le passage de la méthode. Leurs empreintes de paquet changent. Les six autres fiches restent celles de l'écran déjà épinglé. L'écran a été réécrit. Aucune fiche n'est validée. Aucun résultat chiffré n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/akb/knowledge/retrieve.py`, `src/asset_ia/response/cite.py`, `src/asset_ia/product/hicp_pilot.py`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`, `notes/revue_file_empreintes_stables_2026-11-25.html`, `notes/etat_pilote_empreinte_texte_2026-11-25.json`.

Tests ajoutés : un texte change l'empreinte ; un autre texte la change encore ; le corps du texte reste absent ; un texte vide laisse l'empreinte inchangée ; l'empreinte d'avant est périmée. Suite entière : 740 passés. Le corpus réel est aligné sur l'écran épinglé. Validées : aucune.

Critères d'acceptation :

- Empreinte du texte dans le paquet, à l'écran et dans la citation : tenu
- Corps du texte absent de l'affichage : tenu
- Seules la méthode et la définition changent : tenu
- Aucune validation : tenu

Pièges traités : l'empreinte du fichier couvre les octets du PDF ; le texte extrait peut encore changer sans elle

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
