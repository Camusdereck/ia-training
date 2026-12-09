prospects = [
             {"nom" :"Koffi", "secteur" : "entreprise de nettoyage", "nb_employes" : "7", "a_un_site" : True, "budget_mensuel_fcfa" : "200_000"},
             
             {"nom" :"Ibrahim", "secteur" : "Quicaillerie", "nb_employes" : "12", "a_un_site" : True, "budget_mensuel_fcfa" : "500_000"},
             {"nom" :"Doumbia", "secteur" : "Mobilier", "nb_employes" : "17", "a_un_site" : True, "budget_mensuel_fcfa" : "40_000"},
             {"nom" :"Konan", "secteur" : "entreprise de nettoyage", "nb_employes" : "5", "a_un_site" : False, "budget_mensuel_fcfa" : "200_000"},
             {"nom" :"Ouattara", "secteur" : "Immobilier", "nb_employes" : "6", "a_un_site" : True, "budget_mensuel_fcfa" : "10_000"},
             {"nom" :"Zeze", "secteur" : "Cabinet comptable", "nb_employes" : "8", "a_un_site" : True, "budget_mensuel_fcfa" : "150_000"},
             {"nom" :"Kone", "secteur" : "Cabinet de formation", "nb_employes" : "10", "a_un_site" : True, "budget_mensuel_fcfa" : "300_000"},
             {"nom" :"Guei", "secteur" : "Cabinet comptable", "nb_employes" : "9", "a_un_site" : True, "budget_mensuel_fcfa" : "100_000"}
            
             ]

def filtrer_par_secteur(prospects, secteur):
    compteur = {}
    for prospect in prospects:
        secteur = prospect["secteur"]
        compteur["secteur"] = compteur.get(secteur, 0) +1

   resultat = []
   for prospect in prospects:
    if compteur[prospect["secteur"]] >= 2:
        resultat.append(prospect)

   return(resultat)



def score_prospect(p):
    score = 0

    if p.get("nb_employes", 0) > 10:
        score += 3

    site = p.get("a_un_site")
    if not site or (isinstance(a_un_site, str) and not a_un_site.strip()):
        score += 3

    if p.get("budget_mensuel_fcfa", 0) > 200_000:
        score += 4

    return score

def top_prospects(prospects, n):
    if n <= 0:
        return []

    classes = sorted(prospects, key=score_prospect, reverse=True)
    return classes[:n]

