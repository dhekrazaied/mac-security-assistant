"""Premier diagnostic : afficher la version de macOS en lecture seule."""

import platform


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

    print("Protection antivirus : pas encore vérifiée")


if __name__ == "__main__":
    main()
