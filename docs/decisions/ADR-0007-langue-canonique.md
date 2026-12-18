# ADR-0007 — Langue canonique des fiches et des clés

## Statut
Décidé le 17 novembre 2026 par le porteur du projet.

## Contexte
Le guide (V-KN-03) laissait le français ou l’anglais. S5.1 ne pouvait pas commencer sans ce choix. Les titres sont bilingues dans les deux cas.

## Décision
- **Texte canonique : français.** C’est la langue lue par le validateur V1. Une fiche n’est pas validée sur un texte mal compris.
- **Clés : anglais**, minuscules, sans accent, motif déjà dans `ids.py` : `ck.demand.price_elasticity`. Les clés ne se changent plus.
- Titres FR et EN tous deux obligatoires. La version anglaise est étiquetée `traduction`. Si le texte français change, la traduction anglaise est à revalider (`translation_stale`).

Les exemples du spec en clés françaises (`ck.demande.elasticite_prix`) sont des illustrations ; les clés réelles suivent l’anglais.

## Conséquences
- `statement`, `title_fr`, `limits` : français.
- `canonical_key` : anglais.
- `title_en` : traduction, jamais prise pour texte de validation.
