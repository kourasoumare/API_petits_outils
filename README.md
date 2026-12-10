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

Toutes les réponses ont le même format JSON :

```json
{"resultat": ..., "erreur": null, "version": "1.1.0"}
```

En cas d'erreur, `resultat` vaut `null` et `erreur` contient le message. Le code HTTP indique le type d'erreur : `400` pour une entrée invalide (y compris un mauvais type, par exemple des lettres à la place d'un nombre), `404` pour une route inconnue.

Les routes des modules sont en `GET`. La route `/lot` est en `POST`, car elle reçoit une liste de valeurs dans le corps de la requête.

### État de l'API

```bash
curl http://localhost:8000/sante
# {"resultat": {"statut": "ok"}, "erreur": null, "version": "1.1.0"}
```

### Math

```bash
curl http://localhost:8000/math/factorielle/5
# {"resultat": 120, "erreur": null, "version": "1.1.0"}

curl http://localhost:8000/math/est_premier/13
# {"resultat": true, "erreur": null, "version": "1.1.0"}

curl http://localhost:8000/math/pgcd/12/18
# {"resultat": 6, "erreur": null, "version": "1.1.0"}

curl http://localhost:8000/math/ppcm/4/6
# {"resultat": 12, "erreur": null, "version": "1.1.0"}
```

### Texte

```bash
curl "http://localhost:8000/texte/inverser?texte=bonjour"
# {"resultat": "ruojnob", "erreur": null, "version": "1.1.0"}

curl "http://localhost:8000/texte/est_palindrome?texte=kayak"
# {"resultat": true, "erreur": null, "version": "1.1.0"}

curl "http://localhost:8000/texte/compter_voyelles?texte=bonjour"
# {"resultat": 3, "erreur": null, "version": "1.1.0"}

curl "http://localhost:8000/texte/compter_mots?texte=Bonjour%20tout%20le%20monde"
# {"resultat": 4, "erreur": null, "version": "1.1.0"}
```

### Conversion

```bash
curl "http://localhost:8000/conversion/celsius_fahrenheit?celsius=100"
# {"resultat": 212.0, "erreur": null, "version": "1.1.0"}

curl "http://localhost:8000/conversion/km_miles?km=10"
# {"resultat": 6.21371, "erreur": null, "version": "1.1.0"}

curl "http://localhost:8000/conversion/euros_devise?montant=10&devise=USD"
# {"resultat": 10.8, "erreur": null, "version": "1.1.0"}

curl "http://localhost:8000/conversion/kg_livres?kg=10"
# {"resultat": 22.0462, "erreur": null, "version": "1.1.0"}
```

### Validation

```bash
curl http://localhost:8000/validation/email_valide/nassira@hetic.net
# {"resultat": true, "erreur": null, "version": "1.1.0"}

curl "http://localhost:8000/validation/mdp_robuste?mdp=Abcdef1!"
# {"resultat": true, "erreur": null, "version": "1.1.0"}

curl http://localhost:8000/validation/code_postal/75001
# {"resultat": true, "erreur": null, "version": "1.1.0"}

curl http://localhost:8000/validation/telephone_valide/0612345678
# {"resultat": true, "erreur": null, "version": "1.1.0"}
```

Le mot de passe est passé en paramètre (`?mdp=`) et non dans l'adresse, car il peut contenir des caractères comme `/`, `#` ou `?`.

### Traitement par lot (POST /lot)

Applique une opération à plusieurs valeurs en un seul appel. Une valeur invalide ne fait pas échouer le lot : elle reçoit son propre message d'erreur.

Opérations disponibles : `factorielle`, `inverser`, `celsius_fahrenheit`, `email_valide`.

```bash
curl -X POST http://localhost:8000/lot \
  -H "Content-Type: application/json" \
  -d '{"operation": "factorielle", "valeurs": [3, 5, -1]}'
```

Réponse :

```json
{
  "resultat": [
    {"valeur": 3, "resultat": 6, "erreur": null},
    {"valeur": 5, "resultat": 120, "erreur": null},
    {"valeur": -1, "resultat": null, "erreur": "n doit être un entier positif ou nul"}
  ],
  "erreur": null,
  "version": "1.1.0"
}
```

Une opération inconnue renvoie une erreur `400` : `{"resultat": null, "erreur": "Opération inconnue : truc", "version": "1.1.0"}`.

### Exemples d'erreurs

```bash
curl http://localhost:8000/math/factorielle/-1
# 400 : {"resultat": null, "erreur": "n doit être un entier positif ou nul", "version": "1.1.0"}

curl http://localhost:8000/math/factorielle/abc
# 400 : {"resultat": null, "erreur": "Entrée invalide.", "version": "1.1.0"}

curl "http://localhost:8000/texte/compter_mots?texte="
# 400 : {"resultat": null, "erreur": "Le texte ne peut pas être vide.", "version": "1.1.0"}
```

## Tests

```bash
pytest
```

Pour mesurer la couverture (80 % minimum exigé par la CI) :

```bash
pytest --cov=app --cov-fail-under=80
```

La CI (GitHub Actions, fichier `.github/workflows/ci.yml`) lance `ruff check`, `ruff format --check` et `pytest` avec 80 % de couverture minimum à chaque push et à chaque pull request.

Vérification du style :

```bash
ruff check .
ruff format .
```

## Modules

| Module | Fonctions | Fichier |
|---|---|---|
| math | `factorielle`, `est_premier`, `pgcd`, `ppcm` | `app/math.py` |
| texte | `inverser`, `est_palindrome`, `compter_voyelles`, `compter_mots` | `app/texte.py` |
| conversion | `celsius_fahrenheit`, `km_miles`, `euros_devise`, `kg_livres` | `app/conversion.py` |
| validation | `email_valide`, `mdp_robuste`, `code_postal`, `telephone_valide` | `app/validation.py` |
| lot | `POST /lot` (une opération par module) | `app/lot.py` |

Chaque module est un `APIRouter` branché dans `app/main.py`. Le format de réponse commun et la gestion des erreurs sont centralisés dans `app/erreurs.py`. Les tests sont dans `tests/`, un fichier par module.

## Contribuer

Le projet utilise un flux basé sur deux branches, `main` et `develop` :

- `develop` est la branche d'intégration : toutes les PR de fonctionnalité y sont fusionnées.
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
| Koura | module texte (`inverser`, `est_palindrome`, `compter_voyelles`, `compter_mots`), route `/sante`, format de réponse commun (`app/erreurs.py`), coordination et revue des PR, versions et releases |
| Jess | module conversion (`celsius_fahrenheit`, `km_miles`, `euros_devise`, `kg_livres`), CI |
| Bambi | module math (`factorielle`, `est_premier`, `pgcd`, `ppcm`), route `POST /lot` |
| Nassira | module validation (`email_valide`, `mdp_robuste`, `code_postal`, `telephone_valide`), README |
