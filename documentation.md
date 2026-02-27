# Documentation : Agenda de Rendez-vous

Ce document explique l'architecture et le fonctionnement du programme de gestion d'agenda de rendez-vous en console, divisé en plusieurs fichiers pour respecter une séparation propre des responsabilités.

## Structure du Projet

Le projet est composé des 4 fichiers suivants :

- **`index.py`** : Point d'entrée principal.
- **`utils.py`** : Logique métier et gestion des données.
- **`validator.py`** : Validation des données saisies.
- **`view.py`** : Affichage et interface utilisateur.

---

### 1. `index.py` (Le Contrôleur Principal)

**Rôle** : C'est le chef d'orchestre du programme. Il gère la boucle principale de l'application et les interactions directes avec l'utilisateur (saisies au clavier).

**Fonctionnement** :

- Importe les autres modules (`utils`, `view`, `validator`).
- Définit des fonctions spécifiques pour chaque action du menu :
  - `action_ajouter_rv()` : Demande la date, l'heure et la description en boucle jusqu'à ce que les formats soient valides (via `validator.py`), puis appelle la fonction d'ajout dans `utils.py`.
  - `action_rechercher_rv()`, `action_supprimer_rv()`, `action_afficher_tous_rv()` : Servent d'intermédiaires entre les saisies clavier de l'utilisateur et les fonctions de traitement de `utils.py`.
- La fonction `main()` affiche le menu en boucle (via `view.py`) et aiguille le choix de l'utilisateur vers la bonne fonction d'action.

### 2. `utils.py` (La Logique et les Données)

**Rôle** : Gère le stockage (en mémoire) et la manipulation des données. C'est ici que l'on trouve les règles de traitement de l'information.

**Fonctionnement** :

- Contient la variable `rendez_vous`, qui est une liste (tableau) globale stockant tous les rendez-vous sous forme de dictionnaires.
- **`ajouter_rv(date, heure, description)`** : Crée un dictionnaire représentant un rendez-vous et l'ajoute à la liste.
- **`rechercher_rv_par_date(date)`** : Parcourt la liste pour trouver et retourner tous les rendez-vous correspondant à une date précise.
- **`afficher_rvs(liste)`** et **`afficher_tous_rv()`** : Formatent et affichent proprement les données d'une liste de rendez-vous à l'écran de la console.
- **`supprimer_rv(index)`** : Supprime un élément de la liste à partir de son indice, après avoir vérifié que cet indice est valide.

### 3. `validator.py` (La Validation)

**Rôle** : S'assure que les données saisies par l'utilisateur sont dans un format correct avant d'être traitées ou enregistrées, afin d'éviter les bugs.

**Fonctionnement** :

- Utilise le module `re` (expressions régulières) et `datetime`.
- **`valider_date(date_str)`** : Vérifie que la chaîne correspond au format `YYYY-MM-DD` (ex: 2024-12-25) et que c'est une date qui existe réellement dans le calendrier.
- **`valider_heure(heure_str)`** : Vérifie via une expression régulière que la chaîne correspond au format 24h `HH:MM` (entre `00:00` et `23:59`).
- Ces fonctions retournent un tuple : un booléen (Vrai si valide, Faux sinon) et un message d'erreur ou de confirmation.

### 4. `view.py` (L'Affichage)

**Rôle** : Gère l'affichage statique de l'application (l'interface utilisateur en console).

**Fonctionnement** :

- Contient uniquement la fonction **`afficher_menu()`**.
- Elle se contente d'afficher le texte du menu principal avec les 5 options disponibles.
- Cette séparation rend le code plus propre : si on veut changer le texte du menu ou le traduire dans une autre langue, on ne modifie que ce fichier, sans toucher à la logique de l'application.
