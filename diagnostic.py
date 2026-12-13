"""Diagnostic en lecture seule : version de macOS et présence de XProtect."""

import platform
from pathlib import Path


def verifier_presence_xprotect():
    emplacements = [
        Path("/Library/Apple/System/Library/CoreServices/XProtect.bundle"),
        Path("/System/Library/CoreServices/XProtect.bundle"),
    ]

    for emplacement in emplacements:
        if emplacement.is_dir():
            print("XProtect : composant repéré")
            print(f"Emplacement : {emplacement}")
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
