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


# ========== Tests US3 Entrée en stock (membre A) ==========
# (à compléter par le membre A)


# ========== Tests US2 Produits (membre A) ==========
class TestProduits(unittest.TestCase):
    def test_ct03_ajout_produit_valide(self):
        stock = stock_exemple()
        b.ajouter_produit(stock, "7001", "Savon", 500, 60)
        self.assertEqual(stock["7001"]["stock"], 60)
        self.assertEqual(stock["7001"]["seuil"], b.SEUIL_ALERTE_PAR_DEFAUT)

    def test_ct04_code_deja_existant_refuse(self):
        with self.assertRaises(b.CodeExistant):
            b.ajouter_produit(stock_exemple(), "6001", "Riz bis", 3000, 5)

    def test_prix_negatif_refuse(self):
        with self.assertRaises(b.PrixInvalide):
            b.ajouter_produit(stock_exemple(), "7002", "Sucre", -100, 5)


# ========== Tests US4 Vente (membre B) ==========
# (à compléter par le membre B)


if __name__ == "__main__":
    unittest.main()
