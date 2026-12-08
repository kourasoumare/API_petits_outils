# API de petits outils

[![CI](https://github.com/kourasoumare/API_petits_outils/actions/workflows/ci.yml/badge.svg)](https://github.com/kourasoumare/API_petits_outils/actions/workflows/ci.yml)

API Python (FastAPI) qui expose de petites fonctions utilitaires : calculs, texte, conversions et validations. Projet d'équipe du module Git et GitHub (HETIC).

## Installation

Prérequis : Python 3.12 et Git.

```bash
git clone https://github.com/kourasoumare/API_petits_outils.git
cd API_petits_outils
python3 -m venv .venv
```

Sous Windows, la commande est `python -m venv .venv` (la commande `python3` n'existe pas toujours).

Activer l'environnement virtuel :

```bash
# Windows (PowerShell)
.venv\Scripts\activate

# macOS / Linux
source .venv/bin/activate
```

Installer les dépendances :

```bash
pip install -r requirements.txt
```

## Lancement

```bash
uvicorn app.main:app --reload
```

L'API tourne sur http://localhost:8000. La documentation interactive (toutes les routes, avec un bouton pour les tester) est générée automatiquement sur http://localhost:8000/docs.

## Exemples de requêtes

Toutes les routes sont en `GET` et renvoient le même format JSON :

```json
{"resultat": ..., "erreur": null, "version": "1.1.0"}
```

En cas d'erreur, `resultat` vaut `null` et `erreur` contient le message. Le code HTTP indique le type d'erreur : `400` pour une entrée invalide (y compris un mauvais type, par exemple des lettres à la place d'un nombre), `404` pour une route inconnue.

```bash
# État de l'API
curl http://localhost:8000/sante
# {"resultat": {"statut": "ok"}, "erreur": null, "version": "1.1.0"}

# Math
curl http://localhost:8000/math/factorielle/5
# {"resultat": 120, "erreur": null, "version": "1.1.0"}

curl http://localhost:8000/math/est_premier/13
# {"resultat": true, "erreur": null, "version": "1.1.0"}

# Validation
curl http://localhost:8000/validation/email_valide/nassira@hetic.net
# {"resultat": true, "erreur": null, "version": "1.1.0"}

curl "http://localhost:8000/validation/mdp_robuste?mdp=Abcdef1!"
# {"resultat": true, "erreur": null, "version": "1.1.0"}

curl http://localhost:8000/validation/code_postal/75001
# {"resultat": true, "erreur": null, "version": "1.1.0"}

# Erreur : entrée invalide
curl http://localhost:8000/math/factorielle/-1
# 400 : {"resultat": null, "erreur": "n doit être un entier positif ou nul", "version": "1.1.0"}

curl http://localhost:8000/math/factorielle/abc
# 400 : {"resultat": null, "erreur": "Entrée invalide.", "version": "1.1.0"}
```

Le mot de passe est passé en paramètre (`?mdp=`) et non dans l'adresse, car il peut contenir des caractères comme `/`, `#` ou `?`.

## Tests

```bash
pytest
```

Pour mesurer la couverture (80 % minimum exigé par la CI) :

```bash
pytest --cov=app --cov-fail-under=80
```

Vérification du style :

```bash
ruff check .
ruff format .
```

## Modules

| Module | Fonctions | Fichier |
|---|---|---|
| math | `factorielle`, `est_premier`, `pgcd` | `app/math.py` |
| texte | `est_palindrome`, `compter_voyelles`, `inverser` | `app/texte.py` |
| conversion | `celsius_fahrenheit`, `km_miles`, `euros_devise` | `app/conversion.py` |
| validation | `email_valide`, `mdp_robuste`, `code_postal` | `app/validation.py` |

Chaque module est un `APIRouter` branché dans `app/main.py`. Les tests sont dans `tests/`, un fichier par module.

## Contribuer

Le projet utilise un flux basé sur deux branches, `main` et `develop` :

- `develop` est la branche d'intégration : toutes les PR y sont fusionnées.
- `main` est la branche stable et livrable : elle est mise à jour par une PR `develop` → `main` à chaque version, avec un tag (`v1.0.0`, `v1.1.0`).

Règles de travail :

1. `main` et `develop` sont protégées : personne ne pousse directement dessus.
2. Une tâche = une issue = une branche = une pull request.
3. On crée toujours sa branche à partir de `develop` à jour :

```bash
git switch develop
git pull
git switch -c feat/<numéro-issue>-<nom>
```

4. Nom de branche : `type/numéro-description`, par exemple `feat/12-code-postal`.
5. Commits atomiques au format Conventional Commits : `type(portée): description à l'impératif`, par exemple `feat(validation): ajouter la fonction code_postal`.
6. Avant chaque commit : `ruff format .`, `ruff check .` puis `pytest`.
7. La pull request vise `develop`, contient `Closes #<numéro>` dans sa description et demande une relecture à un autre membre.
8. Un relecteur écrit un commentaire argumenté avant d'approuver (au moins 1 approbation et la CI verte pour fusionner).

## Équipe

| Membre | Contribution |
|---|---|
| Koura | module texte (`inverser`, `est_palindrome`, `compter_voyelles`), route `/sante`, coordination et revue des PR |
| Jess | module conversion (`celsius_fahrenheit`, `km_miles`, `euros_devise`), CI |
| Bambi | module math (`factorielle`, `est_premier`, `pgcd`), route `POST /lot` |
| Nassira | module validation (`email_valide`, `mdp_robuste`, `code_postal`), README |