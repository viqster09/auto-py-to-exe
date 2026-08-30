"""
Script de compilation : transforme todo_gui.py en un .exe autonome.

Prérequis :
    pip install pyinstaller

Utilisation :
    python build.py

Le .exe final se trouve ensuite dans le dossier dist/.
"""

import subprocess
import sys
import shutil
from pathlib import Path

SCRIPT_A_COMPILER = "Mettez ce que vous voulez compiler ici (ex: todo_gui.py)"  #changez ce nom pour le script que vous voulez compiler
NOM_EXE = "GestionnaireTaches" # optionnel : mets ici le chemin d'un .ico si tu en as un


def verifier_pyinstaller():
    """Vérifie que PyInstaller est installé, sinon propose de l'installer."""
    try:
        import PyInstaller  # noqa: F401
        return True
    except ImportError:
        print("PyInstaller n'est pas installé.")
        reponse = input("L'installer maintenant avec pip ? (o/n) : ").strip().lower()
        if reponse == "o":
            subprocess.run([sys.executable, "-m", "pip", "install", "pyinstaller"], check=True)
            return True
        return False


def nettoyer_anciens_dossiers():
    """Supprime les dossiers build/ et dist/ d'une compilation précédente, si présents."""
    for dossier in ("build", "dist"):
        chemin = Path(dossier)
        if chemin.exists():
            shutil.rmtree(chemin)
            print(f"Ancien dossier '{dossier}' supprimé.")


def compiler():
    """Lance PyInstaller avec les bonnes options."""
    if not Path(SCRIPT_A_COMPILER).exists():
        print(f"Erreur : '{SCRIPT_A_COMPILER}' est introuvable dans ce dossier.")
        print("Place ce script build.py dans le même dossier que todo_gui.py.")
        return False

    commande = [
        sys.executable, "-m", "PyInstaller",
        "--onefile",
        "--windowed",
        "--name", NOM_EXE,
        SCRIPT_A_COMPILER,
    ]

    print("Compilation en cours, ça peut prendre une minute...")
    resultat = subprocess.run(commande)

    return resultat.returncode == 0


def main():
    if not verifier_pyinstaller():
        print("Compilation annulée : PyInstaller est requis.")
        return

    nettoyer_anciens_dossiers()

    if compiler():
        exe_path = Path("dist") / f"{NOM_EXE}.exe"
        print(f"\nRéussi ! Ton exécutable est ici : {exe_path.resolve()}")
    else:
        print("\nLa compilation a échoué. Regarde le message d'erreur ci-dessus.")


if __name__ == "__main__":
    main()