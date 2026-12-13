commandes = [
    {"client": "Konan", "plat": "Garba", "montant": "1 500", "livraison": "oui"},
    {"client": "Fatou", "plat": "Poulet braisé", "montant": "6 000", "livraison": "non"},
    {"client": "Yao", "plat": "Attiéké poisson", "montant": "3 500", "livraison": "oui"},
    {"client": "Mariam", "plat": "Kedjenou", "montant": "7 500", "livraison": "oui"},
    {"client": "Serge", "plat": "Alloco", "montant": "1 000", "livraison": "non"},
]

somme = 0
livraison = 0
Grosses_commandes = 0

for commande in commandes:
    commande["montant"] = commande["montant"].replace(" ", "")
    commande["montant"] = int(commande["montant"])
    
    if commande["montant"] >= 5000 :
         Grosses_commandes += commande["montant"]
    
    
    
    if commande["livraison"] == "oui":
         commande["montant"] += 500 
         livraison += 1

    somme += commande["montant"]

print(f"Total du jour : {somme} FCFA")
print(f"Livraison : {livraison}")
print(f"Grosses commandes : {Grosses_commandes}")
    
    