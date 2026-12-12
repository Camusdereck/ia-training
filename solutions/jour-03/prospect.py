prospect = {
    "nom": "Kouamé Aya",
    "entreprise": "Pharmacie Les Palmiers",
    "ville": "Cocody",
    "budget": "250 000",
    "statut": "nouveau"
}

print(f"Prospect : {prospect['nom']} ({prospect['entreprise']})")
prospect["budget"] = int(prospect["budget"].replace(" ", ""))
prospect["statut"] = "contacté"
prospect["telephone"] = "07 08 12 34 56"

for cle, valeur in prospect.items():
    print(f"{cle} : {valeur}")

print(f"budget : {prospect['budget']} FCFA")