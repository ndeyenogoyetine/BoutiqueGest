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
class TestVente(unittest.TestCase):
    def test_ct07_vente_de_2_riz_total_7000_et_stock_22(self):
        stock = stock_exemple()
        self.assertEqual(b.enregistrer_vente(stock, [("6001", 2)]), 7000)
        self.assertEqual(stock["6001"]["stock"], 22)

    def test_ct08_code_inconnu_refuse_sans_changer_le_stock(self):
        stock = stock_exemple()
        with self.assertRaises(b.ProduitInconnu):
            b.enregistrer_vente(stock, [("9999", 1)])
        self.assertEqual(stock["6001"]["stock"], 24)

    def test_ct09_stock_insuffisant_refuse_toute_la_vente(self):
        stock = stock_exemple()
        with self.assertRaises(b.StockInsuffisant):
            b.enregistrer_vente(stock, [("6001", 2), ("6002", 4)])
        self.assertEqual((stock["6001"]["stock"], stock["6002"]["stock"]), (24, 3))

    def test_total_deux_lignes(self):
        lignes = [{"quantite": 2, "prix": 3500}, {"quantite": 1, "prix": 1800}]
        self.assertEqual(b.calculer_total(lignes), 8800)

    def test_total_vente_vide(self):
        self.assertEqual(b.calculer_total([]), 0)


if __name__ == "__main__":
    unittest.main()
