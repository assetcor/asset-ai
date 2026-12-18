# ADR-0019 — Cadre V1 (18 novembre 2026)

## Statut
Décidé le 18 novembre 2026 par le porteur du projet. Les faits Q13, Q23, Q29–Q34 restent ouverts.

## Décision

### Infra
- `db-push` : projet **AKB seulement**, d’abord le projet de développement. Le script refuse si `AKB_SUPABASE_PROJECT_REF` est absent ou distinct de la cible. Jamais Play.
- Tâches planifiées : **cron local seulement**. Pas d’hébergeur d’envoi tant que l’audit du dimanche n’est pas clos.
- Phase 11 : **fermée**.

### Données et modèles
- Bitcoin à l’échéance : **fixture de test** jusqu’à choix d’une source réelle par le porteur (V-GV-09).
- Passerelle modèles : **refuse** tant que fournisseur, `model_id` et version ne sont pas épinglés. Classes autorisées plus tard : `public` et `interne`. Jamais `donnees_joueurs`.
- Recherche documents : **plein texte**, pas d’embeddings (V-LB-02).
- Calcul AQE : **refuser** si une constante catalogue « à sourcer » manque (déjà `AMBIGUOUS_INPUT` / V-AR-03). Tableau sourcé seulement pour le premier rapport, quand le thème sera complet.

### Connaissance et Library
- Pas de revalidation **automatique** en V1. Expiration obligatoire sur K08 (`parametre_date`). Minima de sources (contrôle à câbler, pas inventé) : léger 1 ; standard 2 ou une fiche AQE avec tests ; fort 2 indépendantes ; critique 1 source primaire datée.
- K12 : **reste dans l’AKB** ; pas d’export (V-KN-08).
- Import catalogue AQE : Markdown, tout en `candidate`, vagues validées par le porteur. Pas d’amorçage tant que le thème n’est pas complet.
- Dépôt documents : **dossier local** ; interface plus tard.
- Appels HTTP V1 : Crossref (mailto), OpenAlex (clé), arXiv (1 req / 3 s) **après relecture arXiv** ; le durcissement du 1er octobre 2026 n’est pas confirmé ici. Autres sources : **aucun appel**. Dépôt manuel autorisé. Pas d’appel réseau dans cette décision.
- Citations : courte, avec référence ; **jamais** de copie intégrale. Pas de plafond de caractères juridique inventé.

### Play
- Règle **« égalité : on garde »** : décision de conception, champ `protocol.tie_rule = keep`.

### Public
- Rien d’exposé au public sans avis juridique écrit (V-LB-09, V-AR-09).

### Produit Research
- Famille **B (macro)** exprimée comme intention. `theme.json` reste vide tant que question datée, périmètre, public et client (ou « aucun, pilote ») ne sont pas fournis par le porteur.
