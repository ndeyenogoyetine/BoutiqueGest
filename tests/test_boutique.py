"""Tests unitaires de BoutiqueGest (unittest ; fonctionne aussi avec pytest)."""
import unittest

from src import boutique as b


def stock_exemple():
    """Jeu de données du plan de tests."""
    return {"6001": {"nom": "Riz 5 kg", "prix": 3500, "stock": 24, "seuil": 5},
            "6002": {"nom": "Huile 1 L", "prix": 1500, "stock": 3, "seuil": 5}}



# ========== Tests US5 Alerte (membre B) ==========
class TestAlerte(unittest.TestCase):
    def test_ct10_stock_egal_ou_inferieur_au_seuil_declenche_l_alerte(self):
        stock = stock_exemple()
        self.assertIn("6002", b.produits_en_alerte(stock))       # 3 < 5
        self.assertNotIn("6001", b.produits_en_alerte(stock))    # 24 > 5
        stock["6001"]["stock"] = 5                               # égal au seuil
        self.assertIn("6001", b.produits_en_alerte(stock))

    def test_ct11_stock_superieur_au_seuil_sans_alerte(self):
        stock = stock_exemple()
        b.enregistrer_entree(stock, "6002", 10)                  # stock = 13
        self.assertNotIn("6002", b.produits_en_alerte(stock))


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
