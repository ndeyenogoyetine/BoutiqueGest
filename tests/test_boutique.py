"""Tests unitaires de BoutiqueGest (unittest ; fonctionne aussi avec pytest)."""
import unittest

from src import boutique as b


def stock_exemple():
    """Jeu de données du plan de tests."""
    return {"6001": {"nom": "Riz 5 kg", "prix": 3500, "stock": 24, "seuil": 5},
            "6002": {"nom": "Huile 1 L", "prix": 1500, "stock": 3, "seuil": 5}}



# ========== Tests US5 Alerte (membre B) ==========
# (à compléter par le membre B)


# ========== Tests US1 Connexion (membre A) ==========
# (à compléter par le membre A)


# ========== Tests US3 Entrée en stock (membre A) ==========
# (à compléter par le membre A)


# ========== Tests US2 Produits (membre A) ==========
# (à compléter par le membre A)


# ========== Tests US4 Vente (membre B) ==========
# (à compléter par le membre B)


if __name__ == "__main__":
    unittest.main()
