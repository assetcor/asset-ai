# Checklist revue S5.2 (pilote IPCH) — libellés

Schéma : `contracts/pilot_review_checklist.v1.json`. Fixtures exemples : `tests/fixtures/pilot_checklist_rejeter.json`, `pilot_checklist_valider.json`.

| Champ | Sens pour le relecteur |
|-------|------------------------|
| `provenance` | Sources et preuves citées correspondent au paquet affiché (empreinte, versions). |
| `qualite_source` | Palier, licence, fraîcheur et registre des sources suffisants pour la fiche. |
| `coherence` | Énoncé, limites, relations et dépendances sans contradiction interne. |
| `reproductibilite` | Cas de référence / AQE / différentiel rejouables ; pas de trou dans la chaîne. |
| `limites` | Limites d’usage et de portée du texte sont explicites et acceptées. |
| `date_validite` | Dates de validité / `expires_on` (paramètre daté) lues sur primaire, pas inventées. |
| `separation_faits` | Distinction faits validés vs candidates ; pas de chiffre libre dans la note. |

Décisions journal pilote : **`rejeter`** ou **`complements`** uniquement ; **`valider`** hors CLI dans ce périmètre. Une checklist « toute à false » = fixture **test E-15**, pas une revue métier documentée.

Usage vague 1 : `docs/produit/vague1-kc06-operateur.md`, `pilot-revue-workflow.md`.