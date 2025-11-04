# webapp-test (Poetry) — Flask + Selenium

Mini application Flask avec un test Selenium **auto‑contenu** qui lance Flask en arrière-plan.
Parfait pour démarrer rapidement et l'utiliser en local ou en CI.

## Prérequis
- Python 3.10+
- [Poetry](https://python-poetry.org/) installé
- Google Chrome installé (dans l'environnement où vous exécutez le test)

## Installation
```bash
poetry install
```

## Lancer le serveur Flask seul (optionnel)
```bash
poetry run python webapp_test/app.py
```
Ouvrir http://127.0.0.1:5000

## Lancer le test Selenium (2 options)

### Option A — Sans pytest (script direct)
```bash
poetry run python tests/test_app.py
```
Le script :
1. démarre Flask dans un thread
2. ouvre Chrome headless
3. remplit le formulaire
4. vérifie le message "Bonjour Jean-Charles !"

### Option B — Avec pytest
```bash
poetry run pytest -q
```

## Notes d'environnement
- Si vous utilisez **WSL**, installez **Chrome pour Linux** dans WSL, ou exécutez le projet **depuis Windows** avec PowerShell (pas de mélange).
- En CI / Docker, gardez les options Chrome :
  - `--headless=new`
  - `--no-sandbox`
  - `--disable-dev-shm-usage`

## Structure
```
webapp-test/
├─ pyproject.toml
├─ README.md
├─ webapp_test/
│  └─ app.py
└─ tests/
   └─ test_app.py
```