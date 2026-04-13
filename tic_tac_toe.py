# Practical 10: Program for Tic Tac Toe game (Console Version)

board = [' ' for _ in range(9)]

def print_board():
    print("\n")
    for i in range(3):
        print(" " + board[i*3] + " | " + board[i*3+1] + " | " + board[i*3+2])
        if i < 2:
            print("---+---+---")
    print("\n")

def check_winner(player):
    win_positions = [
        [0,1,2], [3,4,5], [6,7,8],  # rows
        [0,3,6], [1,4,7], [2,5,8],  # columns
        [0,4,8], [2,4,6]             # diagonals
    ]
    for pos in win_positions:
        if board[pos[0]] == board[pos[1]] == board[pos[2]] == player:
            return True
    return False

def is_draw():
    return ' ' not in board

def play_game():
    current_player = 'X'
    print("Tic Tac Toe")
    print("Positions are numbered 1 to 9 as follows:")
    print("1 | 2 | 3")
    print("4 | 5 | 6")
    print("7 | 8 | 9")

    while True:
        print_board()
        try:
            move = int(input(f"Player {current_player}, enter position (1-9): ")) - 1
            if move < 0 or move > 8:
                print("Invalid position! Try again.")
                continue
            if board[move] != ' ':
                print("Position already taken! Try again.")
                continue

            board[move] = current_player

            if check_winner(current_player):
                print_board()
                print(f"Player {current_player} wins!")
                break

            if is_draw():
                print_board()
                print("It's a draw!")
                break

            # Switch player
            current_player = 'O' if current_player == 'X' else 'X'

        except ValueError:
            print("Invalid input! Enter a number between 1 and 9.")

play_game()
