"""BoutiqueGest : règles métier de la boutique (stock et ventes)."""
import hashlib
import hmac
import os

# Seuil d'alerte appliqué aux nouveaux produits (quantité en stock).
SEUIL_ALERTE_PAR_DEFAUT = 5


class BoutiqueErreur(Exception):
    """Erreur de base des règles métier."""


class ProduitInconnu(BoutiqueErreur):
    pass


class QuantiteInvalide(BoutiqueErreur):
    pass


class StockInsuffisant(BoutiqueErreur):
    pass


class CodeExistant(BoutiqueErreur):
    pass


class PrixInvalide(BoutiqueErreur):
    pass


class ConnexionRefusee(BoutiqueErreur):
    pass


def _produit(stock, code):
    """Retourne le produit de code donné ; ProduitInconnu s'il n'existe pas."""
    if code not in stock:
        raise ProduitInconnu("Produit inconnu")
    return stock[code]


# ========== US1 Connexion (membre A) ==========
# (à compléter par le membre A)


# ========== US2 Produits (membre A) ==========
# (à compléter par le membre A)


# ========== US3 Entrée en stock (membre A) ==========
def enregistrer_entree(stock, code, quantite):
    """Ajoute une quantité reçue au stock ; refuse 0, un négatif ou un non-entier."""
    produit = _produit(stock, code)
    if not isinstance(quantite, int) or quantite <= 0:
        raise QuantiteInvalide("Quantité entière positive requise")
    produit["stock"] += quantite
    return produit["stock"]


# ========== US4 Vente (membre B) ==========
# (à compléter par le membre B)


# ========== US5 Alerte de stock bas (membre B) ==========
# (à compléter par le membre B)
