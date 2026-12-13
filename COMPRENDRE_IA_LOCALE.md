# Comprendre ia_locale.py, ligne par ligne

Ce guide couvre le fichier [ia_locale.py](ia_locale.py). Pour l'installation et
le premier essai, suivre [le démarrage](DEMARRAGE.md). Pour les commandes et
les limites du diagnostic, consulter [le README](README.md).

Les lignes vides servent à
séparer les idées. Elles n'exécutent rien. Les numéros correspondent à cette
version du fichier ; ils peuvent changer lors des prochaines étapes.

## Le trajet d'une demande

`diagnostic.py` collecte les observations. Il appelle `expliquer_diagnostic` dans
`ia_locale.py`. Cette fonction réutilise `preparer_demande_ia` dans `analyse_ia.py`
pour sélectionner les observations et préparer les consignes. Elle envoie ensuite
la demande à Ollama sur le Mac. Ollama exécute le modèle téléchargé. Le texte
retourné est affiché et enregistré par `diagnostic.py`.

Une fonction est un bloc de code réutilisable. Un dictionnaire associe des noms
à des valeurs. Une exception signale une erreur que le programme peut traiter.
JSON est un format texte utilisé pour échanger des données entre programmes.

## Les imports et les paramètres

| Ligne | Explication |
|---|---|
| 1 | Le texte entre trois guillemets décrit le rôle du fichier. Il ne lance pas le modèle. |
| 3 | `import json` donne accès aux fonctions de conversion entre dictionnaires Python et texte JSON. |
| 4 | Importe les erreurs HTTP et les erreurs de connexion, afin de pouvoir les reconnaître. |
| 5 | Importe les outils Python servant à construire une requête et à gérer sa connexion. Aucun paquet supplémentaire n'est nécessaire. |
| 7 | Réutilise notre fonction qui prépare les consignes et sélectionne les observations utiles. |
| 9 | Liste les deux noms de modèles acceptés. Un nom comme `gemma3:4b` identifie un modèle ; `4b` désigne une taille d'environ quatre milliards de paramètres. |
| 10 | Fixe l'adresse de l'API locale. `127.0.0.1` désigne ce Mac, `11434` est le port du service Ollama et `/api/generate` est le chemin de génération. |

## Signaler les erreurs et refuser les redirections

| Ligne | Explication |
|---|---|
| 13 | Déclare un type d'erreur propre à notre projet, dérivé du type Python `Exception`. |
| 14 | Décrit ce type. Le programme principal pourra afficher son message sans une longue trace technique. |
| 17 | Définit un gestionnaire de redirections basé sur celui de Python. Une redirection demande au client de contacter une autre adresse. |
| 18 | Remplace la méthode appelée lorsqu'une redirection est proposée. Ses paramètres décrivent la requête et la nouvelle destination. |
| 19 | Commentaire expliquant pourquoi on refuse ce changement d'adresse. Le signe `#` introduit un commentaire. |
| 20 | Retourner `None` refuse la redirection. Le programme ne suit donc pas une autre destination. |

## Préparer la demande

| Ligne | Explication |
|---|---|
| 23 | Définit la fonction. Elle reçoit le diagnostic et utilise `gemma3:4b` si aucun autre modèle n'est indiqué. La définition seule ne déclenche aucun appel. |
| 24 | Vérifie si le modèle demandé appartient à la liste autorisée. |
| 25 | Arrête l'analyse avec un message si le modèle n'est pas autorisé. Aucun appel réseau n'a encore eu lieu. |
| 27 | Commentaire annonçant la construction des données. |
| 28 | Ouvre le dictionnaire qui sera envoyé à Ollama. |
| 29 | Le champ `model` contient le nom du modèle à exécuter. |
| 30 | Le champ `prompt` contient les consignes et les observations sélectionnées par notre fonction existante. Les chemins locaux et la date sont omis. |
| 31 | `stream: False` demande de recevoir la réponse en une seule fois plutôt que par petits morceaux. |
| 32 | `keep_alive: 0` demande à Ollama de décharger le modèle de la mémoire après la réponse. Il reste installé sur le disque. |
| 33 | `temperature` réduit la variation des réponses, sans garantir leur exactitude. `num_ctx` fixe la fenêtre de contexte à 4096 tokens. `num_predict` limite la génération à 768 tokens. Un token est une unité de texte, pas nécessairement un mot. |
| 34 | Ferme le dictionnaire. |
| 35 | Commence la création de l'objet requête HTTP. Cela prépare la demande mais ne l'envoie pas encore. |
| 36 | Utilise l'adresse locale fixée à la ligne 10. |
| 37 | Convertit le dictionnaire en texte JSON, puis en octets UTF-8, le format transmis à l'API. |
| 38 | Indique au destinataire que le corps de la demande est du JSON. |
| 39 | Utilise la méthode HTTP `POST` pour envoyer les données à traiter. |
| 40 | Termine la création de la requête. |

## Envoyer et gérer les erreurs de connexion

| Ligne | Explication |
|---|---|
| 42 | Commentaire expliquant la portée de la connexion. |
| 43 | Crée le client HTTP. `ProxyHandler({})` évite les proxys configurés dans l'environnement. `SansRedirection()` refuse les redirections. |
| 44 | Commence un bloc `try` : si une erreur survient, les blocs `except` correspondants pourront la traiter. |
| 45 | Envoie réellement la demande. Le délai d'attente est de 180 secondes. `with` permet de fermer la connexion à la sortie du bloc. |
| 46 | Lit au maximum 1 000 001 octets. L'octet supplémentaire permet de repérer une réponse dépassant la limite de 1 000 000. |
| 47 | Intercepte une réponse HTTP indiquant une erreur. Ce bloc est placé avant celui des erreurs de connexion plus générales. |
| 48 | Distingue le code HTTP 404, qui peut notamment indiquer que le modèle n'est pas disponible. |
| 49 | Fournit la commande de téléchargement du modèle. `f` permet d'insérer le nom du modèle dans le message. `from None` masque le détail technique de l'erreur initiale lors de l'affichage. |
| 50 | Pour les autres codes HTTP, affiche le code reçu plutôt que d'inventer une explication IA. |
| 51 | Intercepte les erreurs de connexion et les erreurs système, dont un délai d'attente dépassé. |
| 52 | Commence la création d'un message d'erreur destiné à l'utilisateur. |
| 53 | Le message suggère d'ouvrir Ollama et de réessayer. |
| 54 | Termine le message et masque la trace initiale, qui n'est pas utile au débutant. |

## Vérifier et retourner la réponse

| Ligne | Explication |
|---|---|
| 56 | Vérifie si la réponse dépasse la taille acceptée. |
| 57 | Refuse une réponse trop volumineuse. |
| 58 | Commence une opération susceptible d'échouer : la lecture du JSON reçu. |
| 59 | Convertit les données JSON en objets Python. Cela permet ensuite d'accéder aux champs par leur nom. |
| 60 | Intercepte une réponse illisible ou mal encodée. |
| 61 | Signale le problème sans présenter le contenu comme une analyse réussie. |
| 63 | Vérifie que le résultat est un dictionnaire et qu'il ne contient pas de message d'erreur non vide. |
| 64 | Refuse un résultat qui ne peut pas être utilisé. |
| 65 | Vérifie que la génération est terminée et n'a pas été coupée par sa limite de longueur. |
| 66 | Signale une réponse incomplète. Le programme principal n'enregistre pas de faux rapport IA réussi. |
| 67 | Récupère le champ `response`, qui contient l'explication générée. |
| 68 | Vérifie que cette explication est du texte et contient autre chose que des espaces. `strip()` enlève les espaces aux extrémités. |
| 69 | Signale une explication vide ou de type inattendu. |
| 71 | Retourne l'explication au programme principal, sans espaces superflus au début ou à la fin. |

## Ce qui déclenche l'analyse dans diagnostic.py

- `--expliquer-ia` active l'appel local. Sans cette option, aucun modèle n'est appelé.
- `--modele gemma3:1b` permet de choisir le plus petit modèle autorisé.
- `expliquer_diagnostic(resultat, modele=arguments.modele)` transmet les observations au module décrit ici.
- `except ErreurIALocale` affiche une erreur claire et retourne un code de sortie 1.
- Si l'appel réussit, le résultat est affiché avec la mention « à vérifier » et enregistré avec le diagnostic et le nom du modèle dans `reports`.

Le code vérifie le format de la réponse, pas la vérité de son contenu. Même un
modèle local peut inventer des informations. Une explication ne prouve donc pas
que XProtect fonctionne ni que le Mac est sain.
