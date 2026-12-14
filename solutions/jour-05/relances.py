prospects = [
    {"nom": "Aya", "entreprise": "Pharmacie Les Palmiers", "budget": "250 000"},
    {"nom": "Koffi", "entreprise": "Agence Immo Riviera", "budget": "400 000"},
    {"nom": "Awa", "entreprise": "Maquis Chez Tantie", "budget": "80 000"},
]

with open("solutions/jour-05/relances.txt", "w", encoding="utf-8 ") as fichier:
    for prospect in prospects :
        budget = int(prospect["budget"].replace(" ", ""))
        message = (f"Bonjour {prospect['nom']}, suite à notre échange pour {prospect['entreprise']} budget {prospect['budget']} FCFA, je vous propose un appel cette semaine.")
        fichier.write(message  + "\n")

print(f"{len(prospects)} messages écrits dans relances.txt")

with open("solutions/jour-05/relances.txt", "r", encoding="utf-8") as fichier:
    print(fichier.read())