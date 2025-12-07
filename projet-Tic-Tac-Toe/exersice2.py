jardin = [
    [".", ".", "."],
    [".", ".", "."],
    [".", ".", "."]
]


def afficher(j):
    for ligne in j:
        print(" ".join(ligne))
    print()  


afficher(jardin)


for tour in range(5):
    print("Tour", tour + 1)

    
    ligne = int(input("Ligne (0-2) : "))
    colonne = int(input("Colonne (0-2) : "))

    
    if jardin[ligne][colonne] == ".":
        jardin[ligne][colonne] = "G"
    else:
        print("Déjà planté ici.")

    
    afficher(jardin)