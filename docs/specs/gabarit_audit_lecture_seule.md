# Prompt d’audit en lecture seule (Guide 9.3)

Mission : audit en LECTURE SEULE du dépôt. Ne modifie aucun fichier.

Règles : cite le fichier et la ligne pour chaque fait ; écris « INTROUVABLE » quand tu ne trouves pas ; ne devine jamais ; n'inclus ni secrets, ni clés, ni données de joueurs dans ta réponse.

1. Stack : langages, versions, frameworks, gestionnaire de paquets, arborescence.

2. Base Supabase : tables, colonnes, index, politiques RLS, fonctions, extensions (pgvector ?), migrations, Edge Functions.

3. Rapport hebdomadaire (AAI v3) : fichiers et scripts, déclencheur (planificateur, cron), ordre des étapes, comment la copie du jeu est produite, comment les « études stockées » sont calculées et stockées (tables, format, version du code), comment les 18 résultats et leurs niveaux (Établi / Indicatif / Non établi) sont calculés, où et comment le texte est généré (code ou modèle de langage ?), quel service envoie l'e-mail (fournisseur, API), format du message.

4. Données externes : API des cours (nom, endpoint, fréquence, délai, historique conservé ?), Marketaux, FRED. Noms des variables d'environnement (sans les valeurs).

5. « Contrôle du 22 octobre » : scripts, commits ou journaux liés, ce qui est recalculé et comparé.

6. Bancs de capital et de prix : définition, variable prédite, trois références, règle d'égalité « garder », origine du chiffre de 20 sujets.

7. Conventions de calcul : méthode de quantile, arrondis, fuseaux horaires.

8. Tests existants : où, quoi, comment les lancer.

Format de sortie : un document Markdown, une section par numéro.
