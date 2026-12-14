# Mac Security Assistant

Projet d'apprentissage en Python : consulter les informations disponibles sur la
protection d'un Mac et obtenir une explication avec un modèle local via Ollama.

[Dépôt GitHub privé](https://github.com/dhekrazaied/mac-security-assistant) ·
[Guide de démarrage](DEMARRAGE.md) ·
[Code IA expliqué ligne par ligne](COMPRENDRE_IA_LOCALE.md)

Le diagnostic affiche la version de macOS et recherche le composant XProtect
dans deux emplacements du système, puis lit sa version si elle est accessible.
Le contrôle de son fonctionnement, l'exécution périodique et l'évaluation
approfondie des réponses IA restent à réaliser.
La présence d'un composant de sécurité ne prouve pas que la protection est active.
Une information inaccessible sera indiquée comme inconnue.

## Démonstration avec Ollama

Exécution réelle de `python3 diagnostic.py --expliquer-ia` avec le modèle local
`gemma3:4b` : diagnostic XProtect, explication en français et sauvegarde du résultat.

![Diagnostic macOS et explication générée localement avec Ollama et Gemma 3](docs/images/diagnostic-ollama.png)

Cette capture montre la sortie brute du modèle. Certaines formulations, notamment
« fonctionne à la version », sont imprécises : seules la présence du composant et
sa version ont été observées. Son fonctionnement et son état de mise à jour
restent non déterminés. L'évaluation de la qualité des réponses reste à poursuivre.

## Prérequis

- Un Mac et Python 3 pour le diagnostic. Aucun paquet Python supplémentaire n'est nécessaire.
- Ollama ouvert et un modèle téléchargé pour l'option `--expliquer-ia` uniquement.
- Aucune clé API nécessaire pour l'analyse locale.

Si vous récupérez une nouvelle copie du projet, utiliser un compte ayant accès
au dépôt privé :

```sh
git clone https://github.com/dhekrazaied/mac-security-assistant.git
cd mac-security-assistant
```

Si le dossier est déjà présent sur le Mac, utiliser cette copie. Toutes les
commandes suivantes se lancent depuis le dossier contenant `diagnostic.py`.

## Commandes disponibles

| Commande | Résultat |
|---|---|
| `python3 diagnostic.py` | Affiche le diagnostic, sans rapport ni appel IA. |
| `python3 diagnostic.py --rapport` | Enregistre aussi le diagnostic brut daté. |
| `python3 diagnostic.py --preparer-ia` | Prépare un fichier à copier dans une IA, sans appel au modèle. |
| `python3 diagnostic.py --expliquer-ia` | Appelle Ollama avec `gemma3:4b` et enregistre l'explication locale. |
| `python3 diagnostic.py --expliquer-ia --modele gemma3:1b` | Utilise le modèle plus petit, à télécharger au préalable. |
| `python3 diagnostic.py --help` | Affiche les options. |

Pour conserver le rapport brut et obtenir une explication dans la même exécution :

```sh
python3 diagnostic.py --rapport --expliquer-ia
```

## Exécuter le premier diagnostic

Depuis le dossier du projet, avec Python 3 :

```sh
python3 diagnostic.py
```

Ce programme lit la version du système et affiche le résultat dans le Terminal.
Il ne modifie aucun réglage. Sans option, il ne contacte aucun modèle et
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

## Automatiser l'explication avec un modèle local

L'intégration Ollama est disponible sur `main`. Une génération avec le vrai modèle
est illustrée dans la démonstration ci-dessus. Les sept tests automatisés passent
avec des réponses simulées ; l'évaluation approfondie de la qualité reste à réaliser.

1. Installer puis ouvrir [Ollama pour macOS](https://ollama.com/download/mac).
2. Vérifier dans le Terminal : `ollama --version`.
3. Télécharger le modèle : `ollama pull gemma3:4b` (environ 3,4 Go, Internet nécessaire).
4. Vérifier sa présence avec `ollama list`.
5. Dans le dossier du projet, lancer :

```sh
python3 diagnostic.py --expliquer-ia
```

La commande contacte uniquement l'API locale `http://127.0.0.1:11434/api/generate`
et sélectionne un modèle installé localement. Aucune clé API n'est nécessaire.
Le programme ne télécharge pas de modèle, ne suit pas de redirection HTTP et
n'utilise pas les proxys de l'environnement. Aucun outil d'action n'est fourni au
modèle. Ollama doit rester ouvert. Le téléchargement initial et les mises à jour
de l'application peuvent utiliser Internet ; ils sont distincts de l'analyse.
Le premier appel peut prendre un moment ; le délai d'attente de la requête est
de 180 secondes.

Une explication réussie est affichée et enregistrée dans `reports/explication-ia-....txt`
avec le diagnostic initial, la date et le nom du modèle pour permettre la comparaison.
Le modèle reçoit uniquement les observations sélectionnées par `analyse_ia.py`,
sans la date ni les chemins locaux. Le modèle est déchargé après chaque demande.

Si nécessaire, choisir le modèle plus petit après téléchargement :

```sh
ollama pull gemma3:1b
python3 diagnostic.py --expliquer-ia --modele gemma3:1b
```

Une erreur de connexion, un modèle absent ou une réponse vide ou tronquée arrête
l'analyse avec un message et un code de sortie 1. Aucun rapport d'explication
réussie n'est enregistré dans ce cas. Un rapport brut demandé avec `--rapport`
peut néanmoins avoir été enregistré avant l'appel IA.

Relire l'explication : sa qualité n'est pas garantie par le fait qu'elle est locale.
Pour l'évaluer, vérifier les trois points suivants : versions correctement citées,
inconnues conservées, aucune affirmation injustifiée sur une infection, la mise à
jour ou le fonctionnement de XProtect.

Lire [l'explication ligne par ligne du module](COMPRENDRE_IA_LOCALE.md).

Tests sans Ollama ni accès réseau :

```sh
python3 -m unittest discover -s tests -v
```

Références : [installation macOS](https://docs.ollama.com/macos),
[API de génération](https://docs.ollama.com/api/generate),
[modèle Gemma 3 4B](https://ollama.com/library/gemma3:4b).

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

| Étape | État |
|---|---|
| Git et dépôt GitHub privé | En place. |
| Version macOS, présence et version XProtect | Implémentées et vérifiées localement. |
| Rapport texte local | Implémenté et vérifié. |
| Préparation manuelle d'une demande IA | Implémentée et essayée dans le chat. |
| Explication automatique via Ollama | Implémentée ; tests simulés réussis et exécution réelle illustrée ci-dessus. Qualité à évaluer davantage. |
| Exécution périodique et évaluation approfondie de l'IA | À réaliser. |

## Organisation des fichiers

| Fichier ou dossier | Rôle |
|---|---|
| [diagnostic.py](diagnostic.py) | Diagnostic, options et sauvegarde des résultats. |
| [analyse_ia.py](analyse_ia.py) | Sélection des observations et préparation des consignes. |
| [ia_locale.py](ia_locale.py) | Connexion à Ollama et vérification du format de la réponse. |
| [tests/test_ia_locale.py](tests/test_ia_locale.py) | Sept tests sans modèle ni requête réseau. |
| [DEMARRAGE.md](DEMARRAGE.md) | Installation et premier essai. |
| [COMPRENDRE_IA_LOCALE.md](COMPRENDRE_IA_LOCALE.md) | Explication du code IA ligne par ligne. |
| `reports/` | Résultats locaux, créés à la première sauvegarde et exclus de Git. |

## Retrouver les résultats

| Nom du fichier | Contenu |
|---|---|
| `diagnostic-….txt` | Diagnostic brut avec date et décalage horaire local. |
| `demande-ia-….txt` | Consignes et observations sélectionnées pour un transfert manuel. |
| `explication-ia-….txt` | Diagnostic initial, nom du modèle et explication marquée « à vérifier ». |

Le chemin du fichier créé est affiché dans le Terminal. Après une première
sauvegarde, `open reports` ouvre le dossier dans Finder.

## Dépannage

| Situation | Vérification ou comportement |
|---|---|
| `ollama` introuvable | Ouvrir Ollama, vérifier son installation et essayer dans un nouveau Terminal. |
| Ollama inaccessible ou trop lent | Vérifier qu'Ollama est ouvert et réessayer. |
| Modèle indisponible | Vérifier `ollama list`, puis utiliser `ollama pull gemma3:4b` si nécessaire. |
| Réponse vide, illisible ou tronquée | L'analyse échoue explicitement ; aucun rapport d'explication réussie n'est créé. |
| Échec d'écriture | Une erreur est affichée et le code de sortie vaut 1. |

Un rapport brut demandé avec `--rapport` peut déjà exister si l'appel IA échoue
ensuite. Chaque exécution reste déclenchée par l'utilisateur : aucune tâche
planifiée n'est installée.

## Organisation Git

- `main` : version de référence.
- Une branche par étape, par exemple `etape-01-demarrage`.
- Une sauvegarde Git (commit) décrit un changement précis.
- Sur GitHub, une demande de fusion (pull request) permet de revoir les changements.
- Après revue et fusion dans `main`, créer la branche de l'étape suivante depuis `main`.

## Données locales

Les rapports, journaux et fichiers `.env` sont exclus de Git. Ne jamais enregistrer
de clés API, de mots de passe ou de rapports contenant des données personnelles
dans les fichiers suivis par Git. Ne pas forcer l'ajout des fichiers exclus.
Le diagnostic et l'explication IA n'ont pas besoin d'être publiés pour partager
le code du projet.
