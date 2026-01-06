liste_depenses = []

def ajouter_depense():
    while True:
        montant = input("Donner le montant : ")
        controleur = True

        for caractere in montant:
            if caractere < '0' or caractere > '9':
                controleur = False

        if controleur and montant!="":
            montant = float(montant)
            break
        else:
            print("Donnez seulement des chiffres pour le montant.")

    categorie = input("Donner la catégorie : ")
    description = input("Donner la description : ")

    depense = {
        "montant": montant,
        "categorie": categorie,
        "description": description
    }

    liste_depenses.append(depense)
    print("Dépense ajoutée avec succès.")
def afficher_depenses():
    if len(liste_depenses) == 0:
        print("Zéro dépense enregistrée.")
    else:
        compteur = 1
        for depense in liste_depenses:
            print(compteur, "-", depense["categorie"], "--",
                  depense["description"], "--",
                  depense["montant"])
            compteur += 1

def total_depenses():
    total = 0
    for depense in liste_depenses:
        total = total + depense["montant"]
    print("Le total des dépenses est :", total)

def depenses_par_categorie():
    if len(liste_depenses) == 0:
        print("Zéro dépense enregistrée.")
    else:
        categories = {}
        for depense in liste_depenses:
            Total = depense["categorie"]

            if Total in categories:
                categories[Total].append(depense["montant"])
            else:
                categories[Total] = [depense["montant"]]

        # print("Affichage dépense par catégorie :")
        # for cat in categories:
            print("-catégorie", Total)
            for montant in categories[Total]:
                print("-dépense", montant, "fcfa")


def menu():
    while True:
        print("\n--- Gestion des dépenses ---")
        print("1. Ajouter une dépense")
        print("2. Afficher toutes les dépenses")
        print("3. Calculer le total des dépenses")
        print("4. Afficher les dépenses par catégorie")
        print("5. Quitter")

        choix = input("Votre choix : ")

        if choix == "1":
            ajouter_depense()
        elif choix == "2":
            afficher_depenses()
        elif choix == "3":
            total_depenses()
        elif choix == "4":
            depenses_par_categorie()
        elif choix == "5":
            print("Fin du programme.")
            break
        else:
            print("Choix invalide, réessayez.")

menu()
