"""Diagnostic en lecture seule : macOS, présence et version de XProtect."""

import platform
import plistlib
from pathlib import Path
from xml.parsers.expat import ExpatError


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


def main():
    print("=== Diagnostic du Mac ===")

    if platform.system() != "Darwin":
        print("Ce diagnostic est prévu pour macOS.")
        return

    version = platform.mac_ver()[0]

    if version:
        print(f"Version de macOS : {version}")
    else:
        print("Version de macOS : inconnue")

    verifier_presence_xprotect()


if __name__ == "__main__":
    main()
