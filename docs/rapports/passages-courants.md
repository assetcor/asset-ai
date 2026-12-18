# Rapport — passages de la version courante

Étape : faire entrer les passages de la version courante lorsqu'ils diffèrent de ceux de la version citée

Résumé : les passages de la version courante entrent dans l'empreinte du paquet lorsqu'ils ne sont pas ceux de la version citée. L'écran de revue et la citation montrent la section, la page, la position, le fait que c'est un extrait, et l'empreinte du texte. Le texte lui-même n'est pas affiché. Un titre qui contient un taux n'est pas affiché. La même version, une liste vide ou une liste identique ne changent pas l'empreinte. Un autre texte la change. Une décision qui cite l'empreinte d'avant cet écart est refusée. Chaque preuve du pilote IPCH cite déjà la version courante. Les huit empreintes restent celles de l'écran déjà épinglé. L'écran n'a pas été réécrit. Aucune fiche n'est validée. Aucun résultat chiffré n'est affiché.

Fichiers créés ou modifiés : `src/asset_ia/akb/knowledge/review.py`, `src/asset_ia/akb/knowledge/retrieve.py`, `src/asset_ia/response/cite.py`, `tests/test_knowledge_review_ui.py`, `docs/produit/vague1-candidates.md`.

Tests ajoutés : une version courante sans passage propre laisse le paquet inchangé sur ce point ; des passages différents le changent sans montrer le texte ni l'identifiant généré ; un autre texte le change encore ; un titre qui porte un taux reste hors de l'écran ; des passages identiques à la version citée reviennent à l'empreinte précédente ; cette empreinte est périmée dès que les passages divergent. Suite entière : 758 passés. Le corpus réel est aligné sur l'écran épinglé. Validées : aucune.

Critères d'acceptation :

- Passages courants différents dans le paquet, à l'écran et dans la citation : tenu
- Texte du passage absent de l'affichage : tenu
- Liste identique ou vide sans effet sur l'empreinte : tenu
- Aucune empreinte IPCH ne change : tenu
- Aucune validation : tenu

Pièges traités : les passages déjà comptés sur la version citée ne sont pas répétés ; un titre porteur d'un taux n'est pas recopié

Écarts avec la spécification : aucun

Points à vérifier restants : `expires_on` de la fiche datée ; la décision humaine sur les six fiches, en citant l'empreinte affichée

Questions : aucune

Décisions à documenter (ADR) : aucune
