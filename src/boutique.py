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
def hasher_mot_de_passe(mot_de_passe, sel):
    """Retourne l'empreinte (hash) du mot de passe : on ne stocke jamais le mot de passe en clair."""
    return hashlib.pbkdf2_hmac("sha256", mot_de_passe.encode("utf-8"), sel.encode("utf-8"), 100_000).hex()


def creer_utilisateur(login, mot_de_passe, role, sel):
    return {"login": login, "role": role, "sel": sel, "hash": hasher_mot_de_passe(mot_de_passe, sel)}


def authentifier(utilisateurs, login, mot_de_passe):
    """Retourne l'utilisateur si le login et le mot de passe sont corrects, sinon None."""
    utilisateur = utilisateurs.get(login)
    if utilisateur is None:
        return None
    empreinte = hasher_mot_de_passe(mot_de_passe, utilisateur["sel"])
    if hmac.compare_digest(empreinte, utilisateur["hash"]):
        return utilisateur
    return None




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
def enregistrer_entree(stock, code, quantite):
    """Ajoute une quantité reçue au stock. Refuse une quantité nulle, négative ou non entière."""
    produit = _produit(stock, code)
    if not isinstance(quantite, int) or isinstance(quantite, bool) or quantite <= 0:
        raise QuantiteInvalide("La quantité doit être un entier strictement positif")
    produit["stock"] += quantite
    return produit["stock"]


# ========== US4 Vente (membre B) ==========

def enregistrer_entree(stock, code, quantite):
    """Ajoute une quantité reçue au stock. Refuse une quantité nulle, négative ou non entière."""
    produit = _produit(stock, code)
    if not isinstance(quantite, int) or isinstance(quantite, bool) or quantite <= 0:
        raise QuantiteInvalide("La quantité doit être un entier strictement positif")
    produit["stock"] += quantite
    return produit["stock"]


# ========== US5 Alerte de stock bas (membre B) ==========
def en_alerte(produit):
    """Vrai si le stock du produit est inférieur ou égal à son seuil d'alerte."""
    return produit["stock"] <= produit["seuil"]


def produits_en_alerte(stock):
    """Liste des codes des produits dont le stock est bas."""
    return sorted(code for code, produit in stock.items() if en_alerte(produit))

# ---------- outil interne ----------

def _produit(stock, code):
    if code not in stock:
        raise ProduitInconnu(f"Produit inconnu : {code}")
    return stock[code]


