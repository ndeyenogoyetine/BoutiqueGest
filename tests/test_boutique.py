
import unittest
from src import boutique as b


def utilisateurs_exemple():
    utilisateurs = {}
    b.creer_utilisateur(utilisateurs, "fatou", "secret123", "vendeur")
    return utilisateurs


# ========== US1 : Connexion ==========

class TestConnexion(unittest.TestCase):

    def test_ct01_connexion_valide(self):
        self.assertEqual(
            b.connecter(utilisateurs_exemple(), "fatou", "secret123"),
            "vendeur"
        )

    def test_ct02_mot_de_passe_errone_refuse(self):
        with self.assertRaises(b.ConnexionRefusee):
            b.connecter(utilisateurs_exemple(), "fatou", "mauvais")

    def test_mot_de_passe_jamais_stocke_en_clair(self):
        self.assertNotIn("secret123", str(utilisateurs_exemple()))


# ========== US2 : Produits ==========

class TestProduits(unittest.TestCase):

    def test_ajouter_produit(self):
        stock = {}
        produit = b.ajouter_produit(stock, "1001", "Riz", 3500, 20)

        self.assertEqual(produit["designation"], "Riz")
        self.assertEqual(produit["prix"], 3500)
        self.assertEqual(produit["stock"], 20)

    def test_code_produit_deja_existant(self):
        stock = {}
        b.ajouter_produit(stock, "1001", "Riz", 3500)

        with self.assertRaises(b.CodeExistant):
            b.ajouter_produit(stock, "1001", "Huile", 1500)

    def test_modifier_et_supprimer_produit(self):
        stock = {}
        b.ajouter_produit(stock, "1001", "Riz", 3500)

        b.modifier_prix(stock, "1001", 4000)
        self.assertEqual(stock["1001"]["prix"], 4000)

        b.supprimer_produit(stock, "1001")
        self.assertNotIn("1001", stock)


# ========== US3 : Entrée en stock ==========

class TestEntreeStock(unittest.TestCase):

    def test_entree_stock_valide(self):
        stock = {}
        b.ajouter_produit(stock, "1001", "Riz", 3500, 10)

        resultat = b.enregistrer_entree(stock, "1001", 5)
        self.assertEqual(resultat, 15)

    def test_entree_stock_quantite_invalide(self):
        stock = {}
        b.ajouter_produit(stock, "1001", "Riz", 3500, 10)

        with self.assertRaises(b.QuantiteInvalide):
            b.enregistrer_entree(stock, "1001", 0)

    def test_entree_stock_produit_inconnu(self):
        stock = {}

        with self.assertRaises(b.ProduitInconnu):
            b.enregistrer_entree(stock, "9999", 5)


# ========== US4 : Vente ==========

class TestVente(unittest.TestCase):

    def test_vente_valide(self):
        stock = {}
        b.ajouter_produit(stock, "2001", "Riz", 3500, 10)

        montant = b.enregistrer_vente(stock, "2001", 2)

        self.assertEqual(montant, 7000)
        self.assertEqual(stock["2001"]["stock"], 8)

    def test_vente_stock_insuffisant(self):
        stock = {}
        b.ajouter_produit(stock, "2001", "Riz", 3500, 3)

        with self.assertRaises(b.StockInsuffisant):
            b.enregistrer_vente(stock, "2001", 5)

    def test_vente_quantite_invalide(self):
        stock = {}
        b.ajouter_produit(stock, "2001", "Riz", 3500, 10)

        with self.assertRaises(b.QuantiteInvalide):
            b.enregistrer_vente(stock, "2001", 0)

# ========== US5 : Alerte de stock bas ==========

class TestAlerteStock(unittest.TestCase):

    def test_produit_stock_bas_detecte(self):
        stock = {}
        b.ajouter_produit(stock, "3001", "Huile", 1500, 3, seuil=5)

        alertes = b.produits_en_alerte(stock)

        self.assertIn("3001", alertes)

    def test_aucune_alerte_stock_suffisant(self):
        stock = {}
        b.ajouter_produit(stock, "3001", "Huile", 1500, 10, seuil=5)

        alertes = b.produits_en_alerte(stock)

        self.assertEqual(alertes, {})

    def test_alerte_au_seuil_exact(self):
        stock = {}
        b.ajouter_produit(stock, "3001", "Huile", 1500, 5, seuil=5)

        alertes = b.produits_en_alerte(stock)

        self.assertIn("3001", alertes)


if __name__ == "__main__":
    unittest.main()
