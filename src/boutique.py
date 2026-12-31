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
def _empreinte(sel, mot_de_passe):
    return hashlib.sha256((sel + mot_de_passe).encode("utf-8")).hexdigest()


def creer_utilisateur(utilisateurs, login, mot_de_passe, role):
    """Enregistre un utilisateur ; seul le hash du mot de passe est conservé.

    (Pour le projet : SHA-256 avec sel. En production, utiliser bcrypt ou argon2.)
    """
    sel = os.urandom(8).hex()
    utilisateurs[login] = {"role": role, "sel": sel,
                           "hash": _empreinte(sel, mot_de_passe)}


def connecter(utilisateurs, login, mot_de_passe):
    """Retourne le rôle de l'utilisateur, ou lève ConnexionRefusee."""
    message = "Identifiant ou mot de passe incorrect"
    utilisateur = utilisateurs.get(login)
    if utilisateur is None:
        raise ConnexionRefusee(message)
    if not hmac.compare_digest(_empreinte(utilisateur["sel"], mot_de_passe),
                               utilisateur["hash"]):
        raise ConnexionRefusee(message)
    return utilisateur["role"]


# ========== US2 Produits (membre A) ==========
def ajouter_produit(stock, code, designation, prix, quantite=0, seuil=SEUIL_ALERTE_PAR_DEFAUT):
    if code in stock:
        raise CodeExistant(f"Le code {code} existe déjà")
    if prix <= 0:
        raise PrixInvalide("Le prix doit être strictement positif")
    stock[code] = {"designation": designation, "prix": prix, "stock": quantite, "seuil": seuil}
    return stock[code]


def modifier_prix(stock, code, nouveau_prix):
    produit = _produit(stock, code)
    if nouveau_prix <= 0:
        raise PrixInvalide("Le prix doit être strictement positif")
    produit["prix"] = nouveau_prix
    return produit


def supprimer_produit(stock, code):
    _produit(stock, code)
    del stock[code]


# ========== US3 Entrée en stock (membre A) ==========

def enregistrer_entree(stock, code, quantite):
    """Ajoute une quantité reçue au stock. Refuse une quantité nulle, négative ou non entière."""
    produit = _produit(stock, code)
    if not isinstance(quantite, int) or isinstance(quantite, bool) or quantite <= 0:
        raise QuantiteInvalide("La quantité doit être un entier strictement positif")
    produit["stock"] += quantite
    return produit["stock"]



# ========== US4 Vente ==========

def enregistrer_vente(stock, code, quantite):
    """Enregistre une vente et retourne le montant total."""
    produit = _produit(stock, code)

    if not isinstance(quantite, int) or isinstance(quantite, bool) or quantite <= 0:
        raise QuantiteInvalide("La quantité doit être un entier strictement positif")

    if produit["stock"] < quantite:
        raise StockInsuffisant("Stock insuffisant pour cette vente")

    produit["stock"] -= quantite
    return produit["prix"] * quantite

# ========== US5 Alerte de stock bas ==========

def produits_en_alerte(stock):
    """Retourne les produits dont le stock est inférieur ou égal au seuil."""
    return {
        code: produit
        for code, produit in stock.items()
        if produit["stock"] <= produit["seuil"]
    }
