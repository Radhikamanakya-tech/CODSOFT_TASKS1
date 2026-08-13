def print_board(board):
    print()
    print(f" {board[0]} | {board[1]} | {board[2]} ")
    print("---+---+---")
    print(f" {board[3]} | {board[4]} | {board[5]} ")
    print("---+---+---")
    print(f" {board[6]} | {board[7]} | {board[8]} ")
    print()


def check_winner(board, player):
    winning_combinations = [
        (0, 1, 2),
        (3, 4, 5),
        (6, 7, 8),
        (0, 3, 6),
        (1, 4, 7),
        (2, 5, 8),
        (0, 4, 8),
        (2, 4, 6)
    ]

    for a, b, c in winning_combinations:
        if board[a] == player and board[b] == player and board[c] == player:
            return True

    return False


def is_draw(board):
    return all(position in ["X", "O"] for position in board)


def minimax(board, is_ai_turn):
    if check_winner(board, "O"):
        return 1

    if check_winner(board, "X"):
        return -1

    if is_draw(board):
        return 0

    if is_ai_turn:
        best_score = -1000

        for i in range(9):
            if board[i] not in ["X", "O"]:
                original = board[i]
                board[i] = "O"

                score = minimax(board, False)

                board[i] = original
                best_score = max(best_score, score)

        return best_score

    else:
        best_score = 1000

        for i in range(9):
            if board[i] not in ["X", "O"]:
                original = board[i]
                board[i] = "X"

                score = minimax(board, True)

                board[i] = original
                best_score = min(best_score, score)

        return best_score


def ai_move(board):
    best_score = -1000
    best_move = None

    for i in range(9):
        if board[i] not in ["X", "O"]:
            original = board[i]
            board[i] = "O"

            score = minimax(board, False)

            board[i] = original

            if score > best_score:
                best_score = score
                best_move = i

    board[best_move] = "O"


def play_game():
    board = ["1", "2", "3", "4", "5", "6", "7", "8", "9"]

    print("================================")
    print("      CODSOFT TIC-TAC-TOE AI")
    print("================================")
    print("You are X")
    print("AI is O")
    print("Enter a number from 1 to 9.")

    while True:
        print_board(board)

        # Human move
        while True:
            try:
                choice = int(input("Your move (1-9): "))
                index = choice - 1

                if index < 0 or index > 8:
                    print("Please enter a number from 1 to 9.")
                elif board[index] in ["X", "O"]:
                    print("That position is already taken.")
                else:
                    board[index] = "X"
                    break

            except ValueError:
                print("Please enter a valid number.")

        if check_winner(board, "X"):
            print_board(board)
            print("Congratulations! You win!")
            break

        if is_draw(board):
            print_board(board)
            print("It's a draw!")
            break

        # AI move
        print("AI is thinking...")
        ai_move(board)

        if check_winner(board, "O"):
            print_board(board)
            print("AI wins! Better luck next time.")
            break

        if is_draw(board):
            print_board(board)
            print("It's a draw!")
            break


if __name__ == "__main__":
    play_game()