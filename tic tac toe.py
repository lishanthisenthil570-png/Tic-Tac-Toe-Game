import random

def print_board(board):
    print("\n")
    for i in range(0, 9, 3):
        print(" " + " | ".join(board[i:i+3]))
        if i < 6:
            print("---+---+---")
    print()

def check_winner(board, player):
    winning_lines = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),
        (0, 3, 6), (1, 4, 7), (2, 5, 8),
        (0, 4, 8), (2, 4, 6)
    ]

    for a, b, c in winning_lines:
        if board[a] == board[b] == board[c] == player:
            return True

    return False

def get_free_cells(board):
    return [i for i in range(9) if board[i] not in ("X", "O")]

def computer_move(board):
    free_cells = get_free_cells(board)

    # Computer tries to win
    for cell in free_cells:
        board[cell] = "O"
        if check_winner(board, "O"):
            return cell
        board[cell] = str(cell + 1)

    # Computer blocks the player
    for cell in free_cells:
        board[cell] = "X"
        if check_winner(board, "X"):
            board[cell] = "O"
            return cell
        board[cell] = str(cell + 1)

    # Pick a random free square
    return random.choice(free_cells)

def play_game():
    print("\n===== TIC TAC TOE GAME =====")
    print("1. Two Players")
    print("2. Play Against Computer")

    while True:
        mode = input("Choose mode (1 or 2): ").strip()
        if mode in ("1", "2"):
            break
        print("Invalid choice! Enter 1 or 2.")

    board = [str(i) for i in range(1, 10)]
    current_player = "X"

    print("\nChoose a square using numbers 1 to 9.")
    print_board(board)

    while True:

        if mode == "2" and current_player == "O":
            move = computer_move(board)
            print("Computer chooses:", move + 1)

        else:
            try:
                move = int(input(
                    f"Player {current_player}, choose (1-9): "
                )) - 1

                if move < 0 or move > 8:
                    print("Invalid square! Choose 1 to 9.")
                    continue

                if board[move] in ("X", "O"):
                    print("Square already taken! Try another.")
                    continue

            except ValueError:
                print("Please enter a valid number!")
                continue

        board[move] = current_player
        print_board(board)

        if check_winner(board, current_player):
            if current_player == "X":
                print("Player X wins!")
            else:
                print("Player O wins!")
            break

        if not get_free_cells(board):
            print("It's a Draw!")
            break

        current_player = "O" if current_player == "X" else "X"

def main():
    while True:
        play_game()

        again = input("\nPlay again? (yes/no): ").strip().lower()

        if again not in ("yes", "y"):
            print("\nThanks for playing Tic Tac Toe!")
            break

if __name__ == "__main__":
    main()