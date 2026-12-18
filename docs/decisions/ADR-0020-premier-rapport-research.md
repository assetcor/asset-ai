# ADR-0020 — Premier rapport Research (pilote)

## Statut
Décidé le 18 novembre 2026. **Amendé le 22 novembre 2026** (question, série, classification, coupure, dépôt Source Data, contrôle AQE). Ce n’est pas une validation de fiches Core Knowledge.

## Décision
- Famille **B (macroéconomie)**.
- Question : contributions de l’**énergie**, de l’**alimentation-alcool-tabac**, des **biens industriels hors énergie** et des **services** à l’inflation **(IPCH)** de la zone euro, **janvier 2025 – septembre 2026**.
- Série : **taux annuel** et **contributions en points** ; zone euro à composition évolutive (**EA20** jusqu’en décembre 2025, **EA21** depuis janvier 2026).
- Classification : **même version** pour 2025 et 2026 ; toute rupture lue dans les métadonnées est **signalée**, jamais lissée.
- Coupure : **septembre 2026** inclus ; date de récupération enregistrée ; **octobre** (estimation rapide) **exclu** ou marqué **provisoire**.
- Registre : **descriptif** ; **aucune causalité** affirmée.
- Données : dépôt **manuel** dans Source Data (`sd.*`) ; **aucun HTTP** ; chaque fichier porte `source`, `retrieved_on`, `content_hash` ; refus sinon.
- Contrôle AQE : différentiel contributions recalculées vs publiées ; écart attendu = **arrondi**.
- Formulation « biens » : voir `theme.json` → `components.biens_hors_energie` (AAT + BINE) et `ipch_hors_energie` (trois postes hors énergie). Ne pas appeler « biens » la somme qui inclut les services.
- Public : lecteur interne / analyste macro. Pas un public cherchant un conseil.
- Client : **aucun** ; livrable **pilote du système**, pas un produit vendu.
- Forme : note courte ponctuelle.
- A-08 : analyse économique générale ; aucune recommandation sur un instrument ; aucune personnalisation.

Vague 1 : fiches **candidate** seulement. Un humain distinct valide. Corpus et fichiers `sd` à déposer à la main (`docs/produit/corpus-manquant.md`).

## Faits Play (lecture du clone, pas une invention)
- V-01 : `git log` 21–24 oct. 2026 vide ; auteur du contrôle du 22 octobre toujours introuvable.
- V-02 : `analytics.subject_map` reste dans Play ; propriétaire métier = porteur Play ; pas d’import dans l’AKB.
- V-03 : `supabase/functions/market-data/index.ts` — Finnhub, CoinGecko, Binance, Yahoo Finance, Stooq. Licences non relues ici.
- V-04 : copie `analytics.market_quote_snapshots` depuis `public.market_quote` ; historique aussi via `historical-data`.
- V-07 : CGU Play : 13 ans minimum, accord du représentant légal ; conservation tant que le compte est actif (`legal/terms-of-service.html`, `legal/privacy-policy.html`).
- V-05 : projet Play distinct (ADR-0001) ; plan tarifaire Play non lu.

## Infra AKB (ADR-0002)
- Projet de dev `ityvadgchtgwhkzgyyuq`, région `eu-west-1`, Postgres 17.
- PITR, pgvector / halfvec, palier exact : **non relus** (V-GV-03 ouvert).
- Pas de `db-push` sans `AKB_SUPABASE_PROJECT_REF`.
