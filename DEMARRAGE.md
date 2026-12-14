# Démarrer Mac Security Assistant

Le [dépôt GitHub privé](https://github.com/dhekrazaied/mac-security-assistant)
existe et contient le diagnostic, la sauvegarde des rapports et l'intégration
locale avec Ollama. Ce guide permet d'utiliser la version actuelle du projet.

## 1. Ouvrir le projet

Si le dossier est déjà présent sur le Mac, ouvrir un Terminal dans ce dossier.
Il n'est pas nécessaire de télécharger une seconde copie.

Pour une nouvelle copie, utiliser un compte ayant accès au dépôt privé :

```sh
git clone https://github.com/dhekrazaied/mac-security-assistant.git
cd mac-security-assistant
```

Toutes les commandes suivantes se lancent depuis le dossier contenant
`diagnostic.py`. Vérifier les outils et la branche actuelle :

```sh
python3 --version
git branch --show-current
```

La version publiée se trouve dans `main`. Pendant une étape d'apprentissage,
rester sur la branche prévue pour cette étape.

## 2. Tester le diagnostic sans IA

```sh
python3 diagnostic.py
```

Le programme affiche la date, la version de macOS et les informations XProtect
accessibles. Les mentions « état non déterminé » sont attendues : le diagnostic
ne confirme pas le fonctionnement effectif ni la mise à jour de la protection.
Aucun rapport n'est enregistré et aucun modèle n'est appelé sans option.

Pour conserver un rapport et ouvrir son dossier :

```sh
python3 diagnostic.py --rapport
open reports
```

Ouvrir le fichier `diagnostic-….txt` le plus récent. Les fichiers restent dans le
dossier local `reports`, exclu de Git.

## 3. Préparer Ollama

Si Ollama est déjà installé, vérifier sa version et passer au téléchargement du
modèle. Sinon, installer [Ollama pour macOS](https://ollama.com/download/mac),
puis ouvrir l'application et un nouveau Terminal.

```sh
ollama --version
ollama pull gemma3:4b
ollama list
```

Le téléchargement utilise Internet et de l'espace disque. `gemma3:4b` doit
apparaître dans la liste avant le premier appel. Garder Ollama ouvert pendant
l'analyse. Aucune clé API n'est nécessaire.

## 4. Obtenir une explication locale

```sh
python3 diagnostic.py --expliquer-ia
```

Le premier appel peut prendre un moment ; la requête possède un délai d'attente
de 180 secondes. En cas de succès, l'explication est affichée et enregistrée dans
`reports/explication-ia-….txt` avec le diagnostic initial et le nom du modèle.
Le programme ne modifie aucun réglage de sécurité.

Comparer la réponse aux observations :

1. Les versions citées correspondent-elles au diagnostic ?
2. Les informations « non déterminées » sont-elles restées inconnues ?
3. L'explication évite-t-elle toute conclusion injustifiée sur une infection,
   la mise à jour ou le fonctionnement de la protection ?

Les tests simulés passent et une génération réelle est illustrée dans le
[README](README.md). La qualité reste à évaluer ; cet essai permet de vérifier
le résultat sur votre installation.

## 5. Comprendre et tester le code

- [README : commandes, limites et dépannage](README.md)
- [ia_locale.py expliqué ligne par ligne](COMPRENDRE_IA_LOCALE.md)

Pour préparer un texte à transférer manuellement, sans appeler de modèle :

```sh
python3 diagnostic.py --preparer-ia
```

Pour afficher les options ou lancer les tests sans Ollama :

```sh
python3 diagnostic.py --help
python3 -m unittest discover -s tests -v
```

## 6. Continuer avec GitHub

Avant une nouvelle étape, terminer ou sauvegarder les changements en cours,
revenir sur `main`, puis récupérer la version publiée :

```sh
git status
git switch main
git pull --ff-only origin main
git switch -c etape-suivante
```

Remplacer `etape-suivante` par le nom choisi. Chaque étape conserve sa branche
et passe par une demande de fusion sur GitHub.

La connexion GitHub sert à récupérer et publier le code. Elle n'est pas nécessaire
pour exécuter une copie déjà présente sur le Mac. Pour la vérifier :

```sh
gh auth status
```

Ne jamais partager de jeton ou de code de connexion dans le chat ni les ajouter
à Git. Les rapports générés doivent également rester hors du dépôt.
