# Rapport — empreinte recalculée du contenu d'une série

Étape : faire entrer l'empreinte recalculée du contenu d'une série lorsqu'elle n'est plus celle citée

Résumé : l'empreinte recalculée du contenu d'une série entre dans le paquet lorsque les observations, la date de disponibilité ou la qualité ne reproduisent plus l'empreinte citée. L'écran de revue et la citation montrent cette empreinte. Le contenu lui-même n'est pas affiché. Une empreinte identique ne change pas le paquet. Un autre contenu le change, même si l'empreinte enregistrée n'a pas bougé. Une décision qui cite l'empreinte d'avant cet écart est refusée. Les séries du pilote IPCH reproduisent encore l'empreinte citée. Les huit empreintes restent celles de l'écran déjà épinglé. L'écran n'a pas été réécrit. Aucune fiche n'est validée. Aucun résultat chiffré n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/akb/knowledge/retrieve.py`, `src/asset_ia/response/cite.py`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : un contenu inchangé laisse le paquet intact ; des observations modifiées sans toucher l'empreinte enregistrée le changent et apparaissent seulement par leur empreinte ; d'autres observations le changent encore ; les valeurs restent absentes ; le retour au contenu cité retrouve le paquet précédent ; ce paquet est périmé dès que le contenu diverge. Suite entière : 768 passés. Le corpus réel est aligné sur l'écran épinglé. Validées : aucune.

Critères d'acceptation :

- Empreinte recalculée du contenu dans le paquet, à l'écran et dans la citation : tenu
- Contenu identique à l'empreinte citée sans effet : tenu
- Observations absentes de l'affichage : tenu
- Aucune empreinte IPCH ne change : tenu
- Aucune validation : tenu

Pièges traités : modifier les observations sans mettre à jour l'empreinte enregistrée restait invisible ; le texte des ruptures de qualité n'est pas recopié

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
