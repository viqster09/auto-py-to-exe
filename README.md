# build.py 🛠️

Petit script utilitaire qui compile un script Python (ex: `todo_gui.py`) en un exécutable Windows autonome (`.exe`), à l'aide de [PyInstaller](https://pyinstaller.org/).

## ✨ Fonctionnalités

- ✅ Vérifie automatiquement si PyInstaller est installé, et propose de l'installer sinon
- 🧹 Nettoie les anciens dossiers `build/` et `dist/` avant chaque compilation
- 📦 Génère un `.exe` unique (`--onefile`) sans console (`--windowed`), avec un nom personnalisé
- 💬 Messages clairs à chaque étape (succès, erreurs, dossier introuvable...)

## 🚀 Utilisation

### 1. Prérequis

- Python 3.x installé
- Le script à compiler (ex: `todo_gui.py`) placé **dans le même dossier** que `build.py`

### 2. Configuration

Ouvre `build.py` et modifie ces deux lignes en haut du fichier :

```python
SCRIPT_A_COMPILER = "todo_gui.py"       # le script Python à transformer en .exe
NOM_EXE = "GestionnaireTaches"          # le nom de l'exécutable final
```

### 3. Lancer la compilation

```bash
python build.py
```

Si PyInstaller n'est pas installé, le script te proposera de l'installer automatiquement (`pip install pyinstaller`).

### 4. Récupérer l'exécutable

Une fois la compilation terminée, l'exécutable se trouve dans :

```
dist/NomDeTonExe.exe
```

## ⚙️ Options PyInstaller utilisées

| Option | Effet |
|---|---|
| `--onefile` | Regroupe tout en un seul fichier `.exe` |
| `--windowed` | Masque la console (adapté aux applications avec interface graphique) |
| `--name` | Définit le nom du fichier `.exe` généré |

## 📁 Structure attendue du projet

```
mon_projet/
├── build.py
├── todo_gui.py          # (ou le script que tu veux compiler)
└── dist/                # créé automatiquement après compilation
    └── GestionnaireTaches.exe
```

## 💡 Astuces

- Pour ajouter une icône personnalisée à l'exécutable, tu peux étendre la commande PyInstaller dans `compiler()` avec l'option `--icon=chemin/vers/icone.ico`.
- Les dossiers `build/` et `dist/` ainsi que le fichier `.spec` généré par PyInstaller peuvent être ajoutés à ton `.gitignore` si tu versionnes ce projet :

```gitignore
build/
dist/
*.spec
```

## ⚠️ Remarque

Ce script est pensé pour Windows (génération d'un `.exe`). Sur macOS/Linux, PyInstaller génère un exécutable natif à la plateforme (pas un `.exe`), mais le script fonctionne de la même façon.
