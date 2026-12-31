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
class TestEntree(unittest.TestCase):
    def test_ct05_entree_de_10_fait_passer_le_stock_de_3_a_13(self):
        stock = stock_exemple()
        b.enregistrer_entree(stock, "6002", 10)
        self.assertEqual(stock["6002"]["stock"], 13)

    def test_ct06_quantite_nulle_ou_negative_refusee(self):
        stock = stock_exemple()
        for quantite in (0, -5):
            with self.assertRaises(b.QuantiteInvalide):
                b.enregistrer_entree(stock, "6002", quantite)
        self.assertEqual(stock["6002"]["stock"], 3)

# ========== Tests US2 Produits (membre A) ==========
# (à compléter par le membre A)


# ========== Tests US4 Vente (membre B) ==========
# (à compléter par le membre B)


if __name__ == "__main__":
    unittest.main()
