taches = []


def afficher_menu():
    print("\n=== GESTION DES TÂCHES ===")
    print("1. Ajouter une tâche")
    print("2. Afficher les tâches")
    print("3. Rechercher une tâche")
    print("4. Modifier une tâche")
    print("5. Supprimer une tâche")
    print("6. Marquer une tâche comme terminée")
    print("0. Quitter")


def ajouter_tache():
    titre = input("Titre de la tâche : ").strip()

    while titre == "":
        print("Erreur : le titre ne peut pas être vide.")
        titre = input("Titre de la tâche : ").strip()

    taches.append({"titre": titre, "terminee": False})
    print("Tâche ajoutée avec succès.")


def afficher_taches():
    if len(taches) == 0:
        print("Aucune tâche dans la liste.")
        return

    print("\n--- Liste des tâches ---")

    for i, tache in enumerate(taches, start=1):
        if tache["terminee"]:
            etat = "Terminée"
        else:
            etat = "À faire"

        print(f"{i}. {tache['titre']} - {etat}")


def rechercher_tache():
    mot_cle = input("Mot-clé à rechercher : ").strip()

    if mot_cle == "":
        print("Erreur : le mot-clé ne peut pas être vide.")
        return

    trouvee = False

    print("\n--- Résultats de la recherche ---")

    for i, tache in enumerate(taches, start=1):
        if mot_cle.lower() in tache["titre"].lower():
            print(f"{i}. {tache['titre']}")
            trouvee = True

    if not trouvee:
        print("Aucune tâche trouvée.")


def modifier_tache():
    if len(taches) == 0:
        print("Aucune tâche dans la liste.")
        return

    afficher_taches()

    try:
        num = int(input("Numéro de la tâche à modifier : "))
    except ValueError:
        print("Erreur : numéro invalide.")
        return

    if num < 1 or num > len(taches):
        print("Erreur : numéro de tâche inexistant.")
        return

    nouveau_titre = input("Nouveau titre : ").strip()

    if nouveau_titre == "":
        print("Erreur : le titre ne peut pas être vide.")
        return

    taches[num - 1]["titre"] = nouveau_titre
    print("Tâche modifiée avec succès.")


def supprimer_tache():
    if len(taches) == 0:
        print("Aucune tâche dans la liste.")
        return

    afficher_taches()

    try:
        num = int(input("Numéro de la tâche à supprimer : "))
    except ValueError:
        print("Erreur : numéro invalide.")
        return

    if num < 1 or num > len(taches):
        print("Erreur : numéro de tâche inexistant.")
        return

    confirmation = input("Confirmer la suppression ? (o/n) : ").strip().lower()

    if confirmation == "o":
        taches.pop(num - 1)
        print("Tâche supprimée avec succès.")
    else:
        print("Suppression annulée.")


def marquer_terminee():
    if len(taches) == 0:
        print("Aucune tâche dans la liste.")
        return

    afficher_taches()

    try:
        num = int(input("Numéro de la tâche à terminer : "))
    except ValueError:
        print("Erreur : numéro invalide.")
        return

    if num < 1 or num > len(taches):
        print("Erreur : numéro de tâche inexistant.")
        return

    taches[num - 1]["terminee"] = True
    print("Tâche marquée comme terminée.")


while True:
    afficher_menu()

    choix = input("Votre choix : ").strip()

    if choix == "1":
        ajouter_tache()

    elif choix == "2":
        afficher_taches()

    elif choix == "3":
        rechercher_tache()

    elif choix == "4":
        modifier_tache()

    elif choix == "5":
        supprimer_tache()

    elif choix == "6":
        marquer_terminee()

    elif choix == "0":
        print("Programme terminé.")
        break

    else:
        print("Erreur : option invalide.")