---
name: skill.proposition_fiche
description: Proposer une fiche Core Knowledge candidate, avec preuves versionnées, sans poser validated.
---

# skill.proposition_fiche

À utiliser seulement pour `knowledge.propose`.

1. Clé canonique `ck.` ; texte français ; titre EN marqué traduction (ADR-0007).
2. Type vague 1 seulement (ADR-0016). Hors vague : `OUT_OF_DOMAIN`.
3. Preuves avec version d'objet. Portée si le type l'exige (KC-04).
4. Statut `candidate`. `validated` naît d'une revue, jamais d'une proposition (KC-17).
5. Constantes et formules : référence de clé, pas de copie dans le skill.
6. Un agent propose ; un humain statue. Même acteur interdit (KC-10).
