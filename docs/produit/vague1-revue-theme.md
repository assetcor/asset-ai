# Vague 1 — règles thème sans preuve externe

| Clé | KC-06 (dépôt) | Statut |
|-----|---------------|--------|
| `ck.inflation.no_causality` | **non** | `candidate` |
| `ck.inflation.no_recommendation` | **non** | `candidate` |

Énoncés : `theme.json` (`causality`, `a08`). **Aucune preuve externe** liée par design au stade pilote — le pilote refuse une preuve inventée.

## Conséquences

- Pas dans la file **`under_review` à six** ; `pilot_vague1_priorities.py` les liste en **`theme_rules_deferred`**.
- `pilot_review_decision.py` → **`fiche hors revue active`** tant que statut ≠ `under_review`.
- Pour atteindre KC-06 : lier une preuve **réelle** sur fiche **candidate** (ADR / specs module 3), rebuild, puis repasser `pilot_kc06_coverage.py` — **décision humaine**, pas d’invention d’auteur ni de passage.

## Revue métier (hors journal pilote six)

Ces règles soutiennent la définition et la méthode sur l’écran sans entrer dans le calcul tant qu’elles ne sont pas validées. Le relecteur peut :

- accepter le statut **candidate** sans preuve documentée tant que le périmètre pilote le permet ;
- ou ouvrir une **évolution produit** (preuve + version) avant toute validation ultérieure.

Références : `vague1-candidates.md`, `vague1-revue-index.md`, invariant AGENTS : ne rien deviner.