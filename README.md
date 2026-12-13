# Mac Security Assistant

Projet d'apprentissage : consulter les informations disponibles sur la protection
d'un Mac, appliquer des règles explicites et ajouter ensuite une explication par IA.

Le projet démarre sans collecteur, sans surveillance automatique et sans intégration IA.
La présence d'un composant de sécurité ne prouve pas que la protection est active.
Une information inaccessible sera indiquée comme inconnue.

## Progression

1. Préparer Git et GitHub.
2. Identifier la version de macOS et la protection utilisée avec des contrôles en lecture seule.
3. Développer un premier contrôle Python et afficher ses limites.
4. Produire un rapport local et tester les erreurs et informations manquantes.
5. Ajouter une explication par IA à partir de données fictives ou expurgées.
6. Ajouter une exécution périodique lorsque le contrôle est validé.

## Organisation Git

- `main` : version de référence.
- Une branche par étape, par exemple `etape-01-demarrage`.
- Une sauvegarde Git (commit) décrit un changement précis.
- Sur GitHub, une demande de fusion (pull request) permet de revoir les changements.
- Après revue et fusion dans `main`, créer la branche de l'étape suivante depuis `main`.

## Données locales

Les rapports, journaux et fichiers `.env` sont exclus de Git. Ne jamais enregistrer
de clés API, de mots de passe ou de rapports contenant des données personnelles
dans les fichiers suivis par Git. L'IA sera ajoutée après validation du collecteur.
