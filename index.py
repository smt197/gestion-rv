import utils
import view
import validator


def action_ajouter_rv():
    print("\n--- Ajouter un rendez-vous ---")
    while True:
        date_rv = input("Entrez la date du RV (YYYY-MM-DD): ")
        valide, message = validator.valider_date(date_rv)
        if valide: 
            break
        print(message)
        
    while True:
        heure_rv = input("Entrez l'heure du RV (HH:MM): ")
        valide, message = validator.valider_heure(heure_rv)
        if valide: 
            break
        print(message)
        
    description = input("Entrez la description: ")
    utils.ajouter_rv(date_rv, heure_rv, description)

def action_rechercher_rv():
    print("\n--- Rechercher un rendez-vous par date ---")
    date_recherche = input("Entrez la date à rechercher (YYYY-MM-DD): ")
    resultats = utils.rechercher_rv_par_date(date_recherche)
    utils.afficher_rvs(resultats)

def action_supprimer_rv():
    print("\n--- Supprimer un rendez-vous ---")
    utils.afficher_tous_rv()
    if len(utils.rendez_vous) > 0:
        try:
            index = int(input("Entrez le numéro du rendez-vous à supprimer: ")) - 1
            utils.supprimer_rv(index)
        except ValueError:
            print("Veuillez entrer un nombre valide.")


def action_afficher_tous_rv():
    print("\n--- Afficher tous les rendez-vous ---")
    utils.afficher_tous_rv()

def main():
    while True:
        view.afficher_menu()
        choix = input("\nChoisissez une option : ")

        if choix == "1":
            action_ajouter_rv()
        elif choix == "2":
            action_rechercher_rv()
        elif choix == "3":
            action_supprimer_rv()
        elif choix == "4":
            action_afficher_tous_rv()
        elif choix == "5":
            print("Au revoir!")
            break
        else:
            print("Option invalide.")


main()
