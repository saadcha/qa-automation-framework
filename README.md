# QA Automation Framework

![Tests](https://github.com/saadcha/qa-automation-framework/actions/workflows/tests.yml/badge.svg)

Framework d'automatisation de tests en Python couvrant les tests **API**, **interface web** et **charge**, exécutés automatiquement à chaque push avec GitHub Actions.

## Ce qui est testé

| Type | Cible | Outils | Tests |
|------|-------|--------|-------|
| API REST | Restful-Booker (réservations, authentification) | Pytest, Requests | 5 |
| Interface web | SauceDemo (connexion, panier, paiement, tri) | Pytest, Playwright, Page Object Model | 8 + 1 échec attendu |
| Charge | Restful-Booker | Locust | 5 utilisateurs, 30 s |

## Stack technique

Python 3.12, Pytest, Playwright, Requests, Locust, pytest-html, GitHub Actions.

## Structure du projet

```
api/            client HTTP pour l'API de réservation
pages/          pages Playwright (Page Object Model)
tests/api/      tests API
tests/ui/       tests d'interface
load/           scénario de charge Locust
.github/        workflow d'intégration continue
conftest.py     fixtures partagées
```

## Lancer les tests

```bash
git clone https://github.com/saadcha/qa-automation-framework.git
cd qa-automation-framework
pip install -r requirements.txt
playwright install chromium
pytest -v
```

Rapport HTML : `pytest --html=rapport.html --self-contained-html`

Test de charge :

```bash
locust -f load/locustfile.py --headless -u 5 -r 1 -t 30s
```

## Intégration continue

À chaque push, GitHub Actions installe les dépendances, lance tous les tests et publie le rapport HTML comme artefact du run.

## Résultat du test de charge

Conditions : 5 utilisateurs, 30 secondes, API publique Restful-Booker, depuis un poste personnel.

| Mesure | Valeur |
|--------|--------|
| Requêtes | 70 |
| Échecs | 0 |
| Temps de réponse médian | 380 ms |
| 95e percentile | 1 200 ms |
| Débit | environ 2,5 requêtes/s |

C'est un test de référence léger sur un service public partagé, pas un test de performance complet.

## Anomalie connue

Le compte `problem_user` de SauceDemo, conçu avec des défauts volontaires, ne trie pas les produits par prix. Le test correspondant est marqué `xfail` et référencé dans l'issue #1.

## Limites

- Les tests s'appuient sur des sites de démonstration publics : ils peuvent être lents ou indisponibles.
- Seul Chromium est testé.
- Pas de tests de sécurité ni d'accessibilité.