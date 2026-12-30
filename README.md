# BoutiqueGest

Règles métier d'une application de gestion de stock et de ventes pour une boutique
(projet tutoré, Licence 3 Informatique de Gestion, UCAB, 2026-2027).

## Membres du binôme

- Membre A : [nom à compléter] (compte Git : [à compléter])
- Membre B : [nom à compléter] (compte Git : [à compléter])

## Contenu

| Dossier / fichier | Rôle |
|---|---|
| `src/boutique.py` | règles métier (Python 3) |
| `tests/test_boutique.py` | 15 tests unitaires |
| `docs/` | plan de tests, fiches d'anomalies, procès-verbal, indicateurs, guide Git |

## Exécuter les tests

Python 3.10 ou plus récent. Depuis la racine du dépôt :

    python -m unittest -v tests.test_boutique

Les mêmes tests s'exécutent aussi avec pytest (`pip install pytest`, puis `python -m pytest -v`).

## Branches

`main` (version stable), `develop` (intégration), `feature/...` (une par membre).
