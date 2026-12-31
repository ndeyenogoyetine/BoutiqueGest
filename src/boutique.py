"""BoutiqueGest : règles métier de la boutique (stock et ventes)."""
import hashlib
import hmac
import os

# Seuil d'alerte appliqué aux nouveaux produits (quantité en stock).
SEUIL_ALERTE_PAR_DEFAUT = 8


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
def ajouter_produit(stock, code, nom, prix, quantite, seuil=None):
    """Crée un produit ; refuse un code existant ou un prix négatif."""
    if code in stock:
        raise CodeExistant("Le code existe déjà")
    if prix < 0:
        raise PrixInvalide("Le prix ne peut pas être négatif")
    if not isinstance(quantite, int) or quantite < 0:
        raise QuantiteInvalide("Quantité entière positive ou nulle requise")
    stock[code] = {"nom": nom, "prix": prix, "stock": quantite,
                   "seuil": SEUIL_ALERTE_PAR_DEFAUT if seuil is None else seuil}


# ========== US3 Entrée en stock (membre A) ==========
# (à compléter par le membre A)


# ========== US4 Vente (membre B) ==========
# (à compléter par le membre B)


# ========== US5 Alerte de stock bas (membre B) ==========
# (à compléter par le membre B)
