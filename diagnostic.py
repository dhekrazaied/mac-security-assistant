"""Diagnostic en lecture seule : macOS, présence et version de XProtect."""

import argparse
import platform
import plistlib
import sys
from contextlib import redirect_stdout
from datetime import datetime
from io import StringIO
from pathlib import Path
from xml.parsers.expat import ExpatError

from analyse_ia import preparer_demande_ia


def lire_version_xprotect(emplacement):
    fichier = emplacement / "Contents" / "Info.plist"

    try:
        with fichier.open("rb") as contenu:
            informations = plistlib.load(contenu)
    except (OSError, plistlib.InvalidFileException, ExpatError, ValueError):
        return "inconnue (fichier inaccessible ou illisible)"

    if isinstance(informations, dict):
        version = informations.get("CFBundleShortVersionString")
        if isinstance(version, str) and version.strip():
            return version.strip()

    return "inconnue (version absente ou invalide)"


def verifier_presence_xprotect():
    emplacements = [
        Path("/Library/Apple/System/Library/CoreServices/XProtect.bundle"),
        Path("/System/Library/CoreServices/XProtect.bundle"),
    ]

    for emplacement in emplacements:
        if emplacement.is_dir():
            print("XProtect : composant repéré")
            print(f"Emplacement : {emplacement}")
            print(f"Version du composant XProtect : {lire_version_xprotect(emplacement)}")
            print("État des mises à jour : non déterminé")
            break
    else:
        print("XProtect : non repéré aux emplacements vérifiés")
        print("Cela ne prouve pas que XProtect est absent ou désactivé.")

    print("État de fonctionnement de la protection : non déterminé")


def afficher_diagnostic():
    print("=== Diagnostic du Mac ===")
    print(f"Date du contrôle : {datetime.now().astimezone().isoformat(timespec='seconds')}")

    if platform.system() != "Darwin":
        print("Ce diagnostic est prévu pour macOS.")
        return

    version = platform.mac_ver()[0]

    if version:
        print(f"Version de macOS : {version}")
    else:
        print("Version de macOS : inconnue")

    verifier_presence_xprotect()


def enregistrer_rapport(contenu, dossier, prefixe="diagnostic"):
    dossier.mkdir(parents=True, exist_ok=True)
    horodatage = datetime.now().astimezone().strftime("%Y%m%d-%H%M%S-%f")
    fichier = dossier / f"{prefixe}-{horodatage}.txt"
    with fichier.open("x", encoding="utf-8") as rapport:
        rapport.write(contenu)
    return fichier


def main():
    options = argparse.ArgumentParser(description="Diagnostic local de macOS et XProtect.")
    options.add_argument(
        "--rapport", action="store_true", help="Enregistrer aussi un rapport texte local."
    )
    options.add_argument(
        "--preparer-ia", action="store_true",
        help="Créer un texte à copier dans une IA, sans envoi automatique."
    )
    arguments = options.parse_args()

    contenu = StringIO()
    with redirect_stdout(contenu):
        afficher_diagnostic()
    resultat = contenu.getvalue()
    print(resultat, end="")

    if arguments.rapport:
        dossier = Path(__file__).resolve().parent / "reports"
        try:
            fichier = enregistrer_rapport(resultat, dossier)
        except OSError as erreur:
            print(f"Impossible d'enregistrer le rapport : {erreur}", file=sys.stderr)
            return 1
        print(f"Rapport enregistré : {fichier}")

    if arguments.preparer_ia:
        dossier = Path(__file__).resolve().parent / "reports"
        try:
            demande = preparer_demande_ia(resultat)
            fichier = enregistrer_rapport(demande, dossier, prefixe="demande-ia")
        except OSError as erreur:
            print(f"Impossible de préparer le fichier pour l'IA : {erreur}", file=sys.stderr)
            return 1
        print(f"Texte pour l'IA enregistré : {fichier}")
        print("Aucune requête IA effectuée. Relisez le fichier avant de le partager.")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
