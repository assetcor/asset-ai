# ADR-0011 — Licences et sources de départ (module 2)

## Statut
Décidé le 17 novembre 2026 par le porteur du projet (poursuite du plan module 2). Compile les décisions déjà prises (réponses de cadrage, D1–D11, ADR-0001) et les vocabulaires déjà dans le socle de gouvernance. Ne tranche pas les thèmes du premier rapport Research.

## Contexte
Le module 2 (Research Library) exige, avant le schéma SQL, un document de décisions : classes de licence, hiérarchie T1–T5, premières sources, projet Supabase, thèmes du premier rapport. Plusieurs de ces points sont déjà Décidés ; T1–T5 et les quatre classes de licence sont Proposés dans le module 2 mais déjà encodés dans `Governance.register_source`.

## Décision proposée

### Déjà décidé (rappel, non renégocié)
- Internal Research et External Research restent distincts.
- Sources gratuites et API déjà disponibles d’abord ; pas d’abonnement tant que la valeur n’est pas mesurée.
- L’AKB fonctionne sans texte intégral : métadonnées, lien, extraits permis, analyses propres.
- Français et anglais en priorité ; la langue d’origine n’est jamais écrasée par une traduction.
- Corpus limité et documenté, pas des milliers de documents peu qualifiés.
- Un agent propose ; un humain valide.
- Documents publics : un fournisseur d’embeddings/OCR n’est appelé que si la licence le permet ; données de joueurs : jamais par défaut.
- Projet Supabase dédié (ADR-0001). Les séries (FRED, IMF, etc.) restent Source Data ; la Library n’en garde que la référence.

### Vocabulaires à figer (déjà dans le socle)
Quatre classes de licence, obligatoires avant toute récupération :

| Classe | Stockage |
|---|---|
| `libre` | Document, texte, passages, embeddings, métadonnées, avec attribution |
| `public_protege` | Métadonnées, lien, extraits permis ; pas de texte intégral sans base claire |
| `restreint` | Métadonnées et lien par défaut ; pas d’envoi du texte à un modèle sans clause |
| `interne` | Texte complet, accès contrôlé ; pas d’envoi externe sans règle |

Cinq niveaux de source, distincts de la vérité du contenu : T1 institutionnel officiel, T2 revue à pairs, T3 working paper / préimpression, T4 document d’entreprise, T5 presse. Un T1 peut contenir une opinion ; un T2 n’est pas une preuve de réplication.

Aucune limite d’API n’est écrite dans un adaptateur. Elle se lit dans le registre, avec `terms_checked_on`.

### Premières sources (métadonnées seulement)
Celles de l’étape 2 du module 2, vérifiées Officielles le 30 octobre 2026 : **Crossref**, **OpenAlex**, **arXiv**. Pas de document `restreint` au départ. NBER / SSRN : référence et lien seulement tant que la classe n’est pas relue. Pas d’adaptateur institutionnel (BCE, INSEE, …) tant que V-LB-04/05 ne sont pas faits.

### Hors de cette ADR
- Thèmes et public du premier rapport Research (V-LB-11).
- Existence d’un corpus PDF déjà produit (V-LB-10).
- Moyen de dépôt manuel (V-LB-12).
- P-08 du module 1 (4 rapports successifs) reste ouvert.

## Conséquences
- L’étape 1 du module 2 (tables Library + registre) peut commencer dès validation.
- Un document `restreint` est refusé à l’ingestion, pas stocké « pour plus tard ».
- Les débits lus en 2026 restent des notes de registre, datées ; un changement de conditions se traduit par une nouvelle date de vérification, pas par une constante.
