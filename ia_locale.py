"""Demander une explication à un modèle Ollama installé sur ce Mac."""

import json
from urllib.error import HTTPError, URLError
from urllib.request import HTTPRedirectHandler, ProxyHandler, Request, build_opener

from analyse_ia import preparer_demande_ia

MODELES_LOCAUX = ("gemma3:4b", "gemma3:1b")
ADRESSE_OLLAMA = "http://127.0.0.1:11434/api/generate"


class ErreurIALocale(Exception):
    """Erreur compréhensible que le programme principal peut afficher."""


class SansRedirection(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        # Ne pas suivre une redirection qui pourrait quitter le Mac.
        return None


def expliquer_diagnostic(diagnostic, modele="gemma3:4b"):
    if modele not in MODELES_LOCAUX:
        raise ErreurIALocale("Choisissez gemma3:4b ou gemma3:1b, installés localement.")

    # Ce dictionnaire décrit la demande envoyée à Ollama.
    donnees = {
        "model": modele,
        "prompt": preparer_demande_ia(diagnostic),
        "stream": False,
        "keep_alive": 0,
        "options": {"temperature": 0.1, "num_ctx": 4096, "num_predict": 768},
    }
    requete = Request(
        ADRESSE_OLLAMA,
        data=json.dumps(donnees).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )

    # Le programme contacte uniquement le Mac, sans proxy ni redirection.
    connexion = build_opener(ProxyHandler({}), SansRedirection())
    try:
        with connexion.open(requete, timeout=180) as reponse:
            contenu = reponse.read(1_000_001)
    except HTTPError as erreur:
        if erreur.code == 404:
            raise ErreurIALocale(f"Modèle indisponible. Lancez : ollama pull {modele}") from None
        raise ErreurIALocale(f"Ollama a renvoyé une erreur HTTP {erreur.code}.") from None
    except (URLError, OSError):
        raise ErreurIALocale(
            "Ollama est inaccessible ou trop lent. Ouvrez Ollama, puis réessayez."
        ) from None

    if len(contenu) > 1_000_000:
        raise ErreurIALocale("La réponse d'Ollama est trop volumineuse.")
    try:
        resultat = json.loads(contenu)
    except (ValueError, UnicodeDecodeError):
        raise ErreurIALocale("La réponse d'Ollama n'est pas un JSON lisible.") from None

    if not isinstance(resultat, dict) or resultat.get("error"):
        raise ErreurIALocale("Ollama n'a pas fourni de résultat exploitable.")
    if resultat.get("done") is not True or resultat.get("done_reason") == "length":
        raise ErreurIALocale("La réponse est incomplète. Aucun rapport IA n'est enregistré.")
    explication = resultat.get("response")
    if not isinstance(explication, str) or not explication.strip():
        raise ErreurIALocale("Ollama a renvoyé une explication vide ou invalide.")

    return explication.strip()
