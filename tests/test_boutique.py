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
# (à compléter par le membre A)


# ========== Tests US4 Vente (membre B) ==========
# (à compléter par le membre B)


if __name__ == "__main__":
    unittest.main()
