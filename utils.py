rendez_vous = []

def ajouter_rv(date_rv, heure_rv, description):
    rv = {
        "date": date_rv,
        "heure": heure_rv,
        "description": description
    }
    rendez_vous.append(rv)
    print("Rendez-vous ajouté avec succès!")

def rechercher_rv_par_date(date_recherche):
    resultats = [rv for rv in rendez_vous if rv["date"] == date_recherche]
    return resultats

def afficher_rvs(liste_rv):
    if not liste_rv:
        print("Aucun rendez-vous trouvé.")
        return
    for i, rv in enumerate(liste_rv, 1):
        print(f"{i}. Date: {rv['date']} | Heure: {rv['heure']} | Description: {rv['description']}")

def afficher_tous_rv():
    afficher_rvs(rendez_vous)

def supprimer_rv(index):
    if 0 <= index < len(rendez_vous):
        del rendez_vous[index]
        print("Rendez-vous supprimé avec succès!")
    else:
        print("Numéro de rendez-vous invalide.")
