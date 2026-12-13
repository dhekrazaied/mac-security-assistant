# Étape 1 — Préparer le projet

## État local

Le dépôt Git est initialisé. La branche `main` contient la base du projet.
La branche `etape-01-demarrage` contient ce guide.
Le dépôt n'est pas encore publié sur GitHub.

## Reconnecter GitHub

Dans votre Terminal, lancez :

```sh
gh auth login --hostname github.com --git-protocol https --web
```

Suivez la connexion dans votre navigateur. Ne partagez pas votre mot de passe,
jeton d'accès ou code de connexion dans le chat.

Vous pouvez ensuite vérifier la connexion :

```sh
gh auth status
```

## Suite accompagnée

Une fois connecté, nous créerons un dépôt GitHub privé et y enverrons `main`
et `etape-01-demarrage`. Nous ouvrirons la première demande de fusion pour
examiner cette étape. Aucun rapport du Mac ne sera publié.

L'étape 2 commencera après la revue et la fusion de l'étape 1.
