solde = 100.0
choix = 0

while choix != 4:
    print("\n1 - Voir le solde")
    print("2 - Déposer de l'argent")
    print("3 - Retirer de l'argent")
    print("4 - Quitter")

    choix = int(input("Votre choix : "))

    if choix == 1:
        print("Solde actuel :", solde, "€")

    elif choix == 2:
        montant = float(input("Montant à déposer : "))
        solde += montant
        print("Nouveau solde :", solde, "€")

    elif choix == 3:
        montant = float(input("Montant à retirer : "))
        if montant > solde:
            print("Solde insuffisant !")
        else:
            solde -= montant
            print("Nouveau solde :", solde, "€")

    elif choix == 4:
        print("Fin du programme.")
    else:
        print("Choix invalide.")