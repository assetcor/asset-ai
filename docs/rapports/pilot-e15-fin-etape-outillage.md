# Rapport de fin d’étape — outillage E-15 pilote IPCH

Étape : **E-15 outillage** (écart `decision_humaine`, levée métier en attente)

Résumé : Chaîne opérateur livrée (snapshot, smoke, verify_outillage, checks×6, gate/prepare hints, playbook, post-datée). Suite **962** collectés ; dernière complète **954 passed, 4 skipped** (`expires_on` null). L’agent s’arrête ; levée = checklist humaine.

Fichiers créés ou modifiés : module `pilot_e15_*`, scripts `scripts/pilot_e15_*`, contrats ADR-0023, docs `docs/produit/pilot-e15-*`, `pilot-e15-livraison-agent.md`, `pilot-e15-checklist-humain.md`.

Tests ajoutés : parcours H–Z, e2e E-15 déposé, post-datée (skip), verify outillage ; `test_p71_matrix` tenu. Résultats : verify_outillage **8 passed** (sans corpus) ; suite complète **954/4 skip** (déc. 2026).

Critères d'acceptation :
- Lecture seule E-15 sans inventer `expires_on` — **OK**
- Gate code 4 si blockers — **OK**
- Triangulation checks / orchestrateur / 7.6 — **OK** (parcours W/P/Q)
- Parcours K après datée — **skip** (datée vide, attendu)

Pièges traités : matrice 7.1 ids strict A–Z (suppléments E-15 hors `ids`) ; parse stderr gate avec `operator_hint` ; skip aligné `dated_fiche_parcours_ready()`.

Écarts avec la spécification : **E-15** ouvert dans `docs/specs/ecarts.json` jusqu’à revue humaine six fiches + fiche datée.

Points à vérifier restants :
1. Saisie humaine `dated_parametre_ipch.json`
2. Six append journal sur corpus déposé
3. Rejouer suite complète après levée (K + post-datée non skip)

Questions : aucune côté outillage.

Décisions à documenter (ADR) : extensions **ADR-0023** (déjà dans le fichier) ; pas de nouvel ADR requis pour cette phase.