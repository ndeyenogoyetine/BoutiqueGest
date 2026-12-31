# Plan de tests (membre A)

Jeu de données : produit **6001** « Riz 5 kg » (3 500 FCFA, stock 24, seuil 5) ;
produit **6002** « Huile 1 L » (1 500 FCFA, stock 3, seuil 5) ; utilisateur « fatou » (vendeur).

| N° | Story | Type | Scénario | Résultat attendu |
|---|---|---|---|---|
| CT1 | US1 | nominal | Saisir le login « fatou » et son bon mot de passe. | Accès accordé. |
| CT2 | US1 | erreur | Saisir un mot de passe erroné. | Accès refusé, message d'erreur. |
| CT3 | US2 | nominal | Ajouter le produit 7001 « Savon », 500 FCFA, quantité 60. | Produit créé, seuil par défaut. |
| CT4 | US2 | erreur | Ajouter un produit avec le code 6001 déjà existant. | Refus : le code existe déjà. |
| CT5 | US3 | nominal | Produit 6002 (stock 3) ; entrée de 10. | Stock = 13. |
| CT6 | US3 | erreur | Entrée de 0, puis de -5. | Refus ; stock inchangé (3). |
| CT7 | US4 | nominal | Vendre 2 unités du produit 6001. | Total 7 000 FCFA ; stock 22. |
| CT8 | US4 | erreur | Saisir le code inconnu 9999. | « Produit inconnu », aucune ligne. |
| CT9 | US4 | erreur | Vendre 2 × 6001 et 4 × 6002 (stock 3). | Vente refusée : « Stock insuffisant » ; aucun stock modifié. |
| CT10 | US5 | nominal | Produit 6002 : stock 3, seuil 5. | Produit en alerte de stock bas. |
| CT11 | US5 | nominal | Après l'entrée de 10 (stock 13). | Plus d'alerte. |

Chaque cas correspond à un test automatisé de `tests/test_boutique.py` (même numéro dans le nom du test).
