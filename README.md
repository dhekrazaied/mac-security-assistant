# Mac Security Assistant

Projet d'apprentissage : consulter les informations disponibles sur la protection
d'un Mac, appliquer des règles explicites et ajouter ensuite une explication par IA.

Le diagnostic affiche la version de macOS et recherche le composant XProtect
dans deux emplacements du système, puis lit sa version si elle est accessible.
La vérification de son fonctionnement,
la surveillance automatique et l'intégration IA restent à développer.
La présence d'un composant de sécurité ne prouve pas que la protection est active.
Une information inaccessible sera indiquée comme inconnue.

## Exécuter le premier diagnostic

Depuis le dossier du projet, avec Python 3 :

```sh
python3 diagnostic.py
```

Ce programme lit la version du système et affiche le résultat dans le Terminal.
Il ne modifie aucun réglage et ne transmet pas les résultats. Sans option,
il n'enregistre pas de rapport.

## Sauvegarder un rapport local

```sh
python3 diagnostic.py --rapport
```

Le diagnostic inclut la date du contrôle avec le décalage horaire local. L'option
`--rapport` enregistre également le texte affiché dans un nouveau fichier UTF-8,
dans le dossier `reports` situé à côté du programme. Le chemin du rapport est
affiché à la fin. Les rapports précédents sont conservés.

Ce dossier est exclu de Git par `.gitignore` : les rapports ne sont pas envoyés
sur GitHub lors d'un ajout normal des fichiers. Aucun appel à une IA n'est effectué.
Si l'enregistrement échoue, le diagnostic reste affiché et le programme signale
l'erreur avec un code de sortie égal à 1.

Pour afficher l'aide : `python3 diagnostic.py --help`.

## Préparer une explication par IA

```sh
python3 diagnostic.py --preparer-ia
```

Cette option prépare un fichier `reports/demande-ia-....txt` avec des consignes
et les observations du diagnostic. Il s'agit d'une préparation : le programme
n'appelle aucun modèle et ne génère pas lui-même l'explication. Aucune clé API
n'est nécessaire.

Le module `analyse_ia.py` sélectionne uniquement les lignes de statut et de version.
Il omet la date, l'emplacement du composant et le chemin du rapport. Cela réduit
les données partagées, sans garantir l'anonymat de tout contenu possible.

1. Ouvrir et relire le fichier créé.
2. Copier son contenu dans l'IA de votre choix si vous souhaitez partager ces observations.
3. Comparer sa réponse aux données : elle doit conserver les limites et les inconnues.

Une réponse qui affirme que XProtect fonctionne ou est à jour ne serait pas
justifiée par ce diagnostic. Les consignes aident à encadrer la réponse mais ne
garantissent pas son exactitude : la vérification humaine reste nécessaire.

Les options peuvent être combinées : `python3 diagnostic.py --rapport --preparer-ia`.
Les deux fichiers restent locaux et sont exclus de Git.

## Comprendre le contrôle de XProtect

Le programme recherche un dossier `XProtect.bundle` aux emplacements suivants :

- `/Library/Apple/System/Library/CoreServices/XProtect.bundle`
- `/System/Library/CoreServices/XProtect.bundle`

`Path` représente un chemin. `is_dir()` vérifie si un dossier est visible à cet
emplacement. La boucle `for` essaie chaque emplacement et `break` s'arrête au
premier dossier repéré. Le bloc `else` de la boucle s'exécute si aucun n'est repéré.

Un composant repéré ne prouve pas que la protection fonctionne ni qu'elle est à
jour. Un composant non repéré peut correspondre à un emplacement différent ou
inaccessible ; ce résultat ne signifie pas « antivirus désactivé ». Les autres
antivirus éventuellement installés ne sont pas recherchés à cette étape.

## Lire la version de XProtect

La fonction `lire_version_xprotect` lit `Contents/Info.plist` dans le composant
repéré. `plistlib` est inclus avec Python et permet de lire ce format Apple.
Le champ `CFBundleShortVersionString` fournit la version déclarée du composant.
Si le fichier est inaccessible, illisible ou ne contient pas de version valide,
le résultat reste « inconnue » et le diagnostic continue.

Ce numéro n'est pas comparé à une référence officielle : le programme ne conclut
donc pas que XProtect est à jour. Il ne vérifie pas non plus la version de tous
les composants ou de toutes les données de protection associés à XProtect.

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
