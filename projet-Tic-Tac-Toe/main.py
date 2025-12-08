# Modification de test pour le commit

# ---- TIC TAC TOE AVEC IA SIMPLE ----
# Projet: Tic Tac Toe – Le pou du soldat
# Objectif: Implémenter une version console jouable à 2 ou contre une IA basique

# 1) Plateau de jeu : 9 cases dans une liste (3x3)
board = [" " for _ in range(9)]

# 2) Afficher le plateau dans la console
def show_board():
    print("\n")
    print(board[0], "|", board[1], "|", board[2])
    print("--+---+--")
    print(board[3], "|", board[4], "|", board[5])
    print("--+---+--")
    print(board[6], "|", board[7], "|", board[8])
    print("\n")

# 3) Vérifier si un joueur gagne
def check_win(player):
    wins = [
        [0,1,2], [3,4,5], [6,7,8], # lignes
        [0,3,6], [1,4,7], [2,5,8], # colonnes
        [0,4,8], [2,4,6]           # diagonales
    ]
    for w in wins:
        if board[w[0]] == board[w[1]] == board[w[2]] == player:
            return True
    return False

# 4) Vérifier match nul
def check_draw():
    return " " not in board

# 5) IA simple : essaie de gagner, sinon joue la première case libre
def ordinateur(board, signe):
    # 1) L'IA teste chaque case vide pour voir si elle peut gagner
    for i in range(9):
        if board[i] == " ":
            board[i] = signe
            if check_win(signe):
                board[i] = " "
                return i
            board[i] = " "
    
    # 2) Sinon elle prend la première case vide
    for i in range(9):
        if board[i] == " ":
            return i
    
    return False

# 6) Choisir mode
mode = input("Mode 1 : 2 joueurs | Mode 2 : Contre l'IA ? (1/2) : ")

# 7) Premier joueur
current_player = "X"

# 8) Boucle principale du jeu
while True:
    show_board()
    print("Tour du joueur:", current_player)

    if mode == "1" or current_player == "X":  # humain
        try:
            move = int(input("Choisissez une case (1-9): ")) - 1
            if move < 0 or move > 8:
                print("Numéro invalide.")
                continue
            if board[move] != " ":
                print("Case occupée, réessayez.")
                continue
        except:
            print("Entrée invalide.")
            continue
    
    else:  # IA joue
        move = ordinateur(board, "O")
        print(">> L’ordinateur joue :", move + 1)

    # Placer le signe
    board[move] = current_player

    # Vérifier victoire
    if check_win(current_player):
        show_board()
        print("🎉 Le joueur", current_player, "a gagné !")
        break

    # Vérifier match nul
    if check_draw():
        show_board()
        print("Match nul 🤝")
        break

    # Changer joueur
    current_player = "O" if current_player == "X" else "X"
