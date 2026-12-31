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
# (à compléter par le membre A)


# ========== US4 Vente (membre B) ==========
def calculer_total(lignes):
    """Total d'une vente : somme de quantité x prix pour chaque ligne."""
    return sum(l["quantite"] * l["prix"] for l in lignes)


def enregistrer_vente(stock, panier):
    """Enregistre une vente ; panier = liste de (code, quantité).

    Tout est vérifié avant de modifier le stock : une vente refusée
    ne change rien."""
    lignes = []
    for code, quantite in panier:
        produit = _produit(stock, code)   # ProduitInconnu si code absent
        if not isinstance(quantite, int) or quantite <= 0:
            raise QuantiteInvalide("Quantité entière positive requise")
        if quantite > produit["stock"]:
            raise StockInsuffisant("Stock insuffisant")
        lignes.append({"code": code, "quantite": quantite,
                       "prix": produit["prix"]})
    for l in lignes:
        stock[l["code"]]["stock"] -= l["quantite"]
    return calculer_total(lignes)


# ========== US5 Alerte de stock bas (membre B) ==========
# (à compléter par le membre B)
