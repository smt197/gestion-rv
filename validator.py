import re
import datetime

def valider_date(date_str):

    pattern = r'^\d{4}-\d{2}-\d{2}$'
    
    if not re.match(pattern, date_str):
        return False, "Format de date invalide. Utilisez YYYY-MM-DD"
    
    try:
        annee, mois, jour = map(int, date_str.split('-'))
        datetime.date(annee, mois, jour)
        return True, "Date valide"
    except ValueError:
        return False, "Date inexistante (mois ou jour invalide)"

def valider_heure(heure_str):

    pattern = r'^([0-1][0-9]|2[0-3]):([0-5][0-9])$'
    
    if re.match(pattern, heure_str):
        return True, "Heure valide"
    else:
        return False, "Format d'heure invalide. Utilisez HH:MM (format 24h)"