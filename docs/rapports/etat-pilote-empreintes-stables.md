# Rapport — empreintes stables

Étape : ne plus faire dépendre l'empreinte du paquet d'un identifiant généré

Résumé : deux reconstructions du même corpus donnent les mêmes huit empreintes. L'empreinte retient la source, l'auteur, la date, le palier et le contenu du passage. Elle ne retient pas l'identifiant tiré au sort du document. L'écran affiche ces empreintes. Les cases restent décochées. Rien n'est validé.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`. Hors dépôt : `notes/revue_file_empreintes_stables_2026-11-25.html`, `notes/revue_file_empreintes_stables_2026-11-25.json`, une ligne ajoutée à `sd/MANIFEST.jsonl`.

Tests ajoutés : `test_packet_digest_ignores_generated_document_ids`, 1 passé. `tests/test_knowledge_review_ui.py` et `tests/test_hicp_pilot.py` relus.

Critères d'acceptation :

- Deux paquets au même contenu, identifiants différents, même empreinte : tenu
- Deux reconstructions du corpus, mêmes empreintes : tenu
- Aucune validation : tenu

Pièges traités : invalider une décision humaine parce qu'un identifiant a été retiré

Écarts avec la spécification : l'écran précédent, `revue_file_empreintes_2026-11-25.html`, porte des empreintes qui incluaient ces identifiants. Ce n'est pas celui à citer.

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte de l'écran stable

Questions : aucune

Décisions à documenter (ADR) : aucune
