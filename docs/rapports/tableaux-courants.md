# Rapport — tableaux de la version courante

Étape : faire entrer les tableaux de la version courante lorsqu'ils diffèrent de ceux de la version citée

Résumé : les tableaux de la version courante entrent dans l'empreinte du paquet lorsqu'ils ne sont pas ceux de la version citée. L'écran de revue et la citation montrent la légende, la page, la vérification, la méthode d'extraction et la confiance. Les cellules ne sont pas affichées. Une légende qui contient un chiffre est refusée. La même version, une liste vide ou une liste identique ne changent pas l'empreinte. D'autres cellules la changent. Une décision qui cite l'empreinte d'avant cet écart est refusée. Aucun document du pilote IPCH n'a de tableau. Les huit empreintes restent celles de l'écran déjà épinglé. L'écran n'a pas été réécrit. Aucune fiche n'est validée. Aucun résultat chiffré n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/akb/knowledge/retrieve.py`, `src/asset_ia/response/cite.py`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : une version courante sans tableau propre laisse le paquet inchangé sur ce point ; un tableau différent le change sans montrer les cellules ni l'identifiant généré ; d'autres cellules le changent encore ; une légende chiffrée est refusée ; un tableau identique à la version citée revient à l'empreinte précédente ; cette empreinte est périmée dès que les cellules divergent. Suite entière : 759 passés. Le corpus réel est aligné sur l'écran épinglé. Validées : aucune.

Critères d'acceptation :

- Tableaux courants différents dans le paquet, à l'écran et dans la citation : tenu
- Cellules absentes de l'affichage : tenu
- Liste identique ou vide sans effet sur l'empreinte : tenu
- Aucune empreinte IPCH ne change : tenu
- Aucune validation : tenu

Pièges traités : les tableaux déjà comptés sur la version citée ne sont pas répétés ; la légende courante reste soumise au refus des chiffres

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
