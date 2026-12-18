# Dossier de revue — S9.4

L’agent prépare. **Vous statuez.** Une case « validé » sans checklist n’existe pas (KP-04). Le relecteur doit voir le volet contradictoire (KP-28).

## Objets

- Brouillon : exemple du guide (S9.3), pas un rapport client.
- Fiche `ck.s93.policy_rate_limit` : passe en `under_review` via `prepare_dossier`.
- Étude interne : `en_attente_validation`.
- Décision attendue : message `knowledge.review.decision` émetteur `validation` (pas `investigation`).
- Étude : transition vers `validee` / `contestee` uniquement par l’acteur `validation`.

## Checklist (sept critères, à cocher par vous)

1. Provenance identifiable
2. Qualité et pertinence de la source
3. Cohérence logique
4. Reproductibilité des calculs
5. Limites, incertitudes, conditions
6. Date de validité
7. Séparation faits, interprétations, hypothèses

Avis divergent : champ `dissent` du message de décision.

## Ce que l’agent ne fait pas

Il ne pose pas `validated`. Il ne clôt pas la divergence. Il ne publie pas (S9.5).
