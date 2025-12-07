# Modification de test pour le commit

# ---- TIC TAC TOE AVEC IA SIMPLE ----

# Création d’un plateau vide
board = [" " for _ in range(9)]

# Afficher le plateau
def show_board():
    print("\n")
    print(board[0], "|", board[1], "|", board[2])
    print("--+---+--")
    print(board[3], "|", board[4], "|", board[5])
    print("--+---+--")
    print(board[6], "|", board[7], "|", board[8])
    print("\n")

# Vérifier si un joueur a gagné
def check_win(player):
    wins = [
        [0,1,2], [3,4,5], [6,7,8], # Lignes
        [0,3,6], [1,4,7], [2,5,8], # Colonnes
        [0,4,8], [2,4,6]           # Diagonales
    ]
    for w in wins:
        if board[w[0]] == board[w[1]] == board[w[2]] == player:
            return True
    return False

# Vérifier un match nul
def check_draw():
    return " " not in board

# ---- IA TRES SIMPLE ----
def ordinateur(board, signe):
    # 1) Si l'IA peut gagner → elle joue là
    for i in range(9):
        if board[i] == " ":
            board[i] = signe
            if check_win(signe):
                board[i] = " "
                return i
            board[i] = " "

    # 2) Sinon elle joue la première case vide
    for i in range(9):
        if board[i] == " ":
            return i

    return False  # si erreur

# Choix du mode de jeu
mode = input("Mode 1 : 2 joueurs | Mode 2 : Contre l'IA ? (1/2) : ")

current_player = "X"

while True:
    show_board()
    print("Tour du joueur:", current_player)

    # Joueur humain
    if mode == "1" or current_player == "X":
        try:
            move = int(input("Choisissez une case (1-9): ")) - 1
            if board[move] != " ":
                print("Case occupée, réessayez.")
                continue
        except:
            print("Entrée invalide.")
            continue

    # IA joue comme joueur 'O'
    else:
        move = ordinateur(board, "O")
        print(">> L’ordinateur joue en case :", move + 1)

    board[move] = current_player

    # Vérifier la victoire
    if check_win(current_player):
        show_board()
        print("🎉 Le joueur", current_player, "a gagné !")
        break

    # Vérifier le match nul
    if check_draw():
        show_board()
        print("Match nul 🤝")
        break

    # Changer de joueur
    current_player = "O" if current_player == "X" else "X"