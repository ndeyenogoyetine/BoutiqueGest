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
def utilisateurs_exemple():
    utilisateurs = {}
    b.creer_utilisateur(utilisateurs, "fatou", "secret123", "vendeur")
    return utilisateurs


class TestConnexion(unittest.TestCase):
    def test_ct01_connexion_valide(self):
        self.assertEqual(b.connecter(utilisateurs_exemple(), "fatou", "secret123"),
                         "vendeur")

    def test_ct02_mot_de_passe_errone_refuse(self):
        with self.assertRaises(b.ConnexionRefusee):
            b.connecter(utilisateurs_exemple(), "fatou", "mauvais")

    def test_mot_de_passe_jamais_stocke_en_clair(self):
        self.assertNotIn("secret123", str(utilisateurs_exemple()))

# ========== Tests US2 Produits ==========

class TestProduits(unittest.TestCase):

    def test_ajouter_produit(self):
        stock = {}

        produit = b.ajouter_produit(
            stock, "1001", "Riz", 3500, 20
        )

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

# ========== Tests US3 Entrée en stock ==========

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


# ========== Tests US4 Vente (membre B) ==========
# (à compléter par le membre B)


if __name__ == "__main__":
    unittest.main()
