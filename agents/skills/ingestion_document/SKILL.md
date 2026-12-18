---
name: skill.ingestion_document
description: Enregistrer un document Library avec licence, source du registre et méthode d'extraction.
---

# skill.ingestion_document

À utiliser seulement pour `library.document.register`.

1. La source est dans `gov_sources`. Limites lues au registre, jamais en dur.
2. Classe de licence obligatoire. `restreint` : s'arrêter (ADR-0011).
3. Extraction : `api_metadata` ou `manuel` dans le message. PDF/OCR hors de ce skill.
4. Dédoublonner par identifiants externes et empreinte. Pas de texte intégral `public_protege`.
5. Aucune donnée de joueur. Aucun secret dans le journal.
6. Connaissance : citer une clé `ck.` si besoin ; ne pas coller une définition.
