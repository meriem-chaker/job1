def main():
    tableau = [1,2,3,4,5,6,7,8,9] 
    choix = int(input("choisir un chiffre entre 1 et 4: "))
    if choix ==1 :
        print_tableau(tableau)
    elif choix == 2:
        print_ligne(tableau)
    elif choix == 3:
        print3(tableau)
    elif choix == 4:
        print_graphique(tableau)


def print_tableau(list):
    print(list)

def print_ligne(tableau):
    print(f"Element 01 : {tableau[0]}")
    print(f"Element 02 : {tableau[1]}")
    print(f"Element 03 : {tableau[2]}")
    print(f"Element 04 : {tableau[3]}")
    print(f"Element 05 : {tableau[4]}")
    print(f"Element 06 : {tableau[5]}")
    print(f"Element 07 : {tableau[6]}")
    print(f"Element 08 : {tableau[7]}")
    print(f"Element 09 : {tableau[8]}")

def print3(tableau):
    print(tableau[0], tableau[1], tableau[2])
    print(tableau[3], tableau[4], tableau[5])
    print(tableau[6], tableau[7], tableau[8])

def print_graphique(tableau):
    print(" ---+---+--- ")
    print(f"| {tableau[0]} | {tableau[1]} | {tableau[2]} |")
    print(" ---+---+--- ")
    print(f"| {tableau[3]} | {tableau[4]} | {tableau[5]} |")
    print(" ---+---+--- ")
    print(f"| {tableau[6]} | {tableau[7]} | {tableau[8]} |")
    print(" ---+---+--- ")

main()  
    


