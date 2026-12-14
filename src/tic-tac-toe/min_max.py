
import logic


def minimax(is_maximizing):
    result = logic.check_winner()

    if result == "O":
        return 1

    if result == "X":
        return -1

    if all(cell != "" for row in logic.board for cell in row):
        return 0

    if is_maximizing:
        best_score = float("-inf")

        for row in range(3):
            for col in range(3):
                if logic.board[row][col] == "":
                    logic.board[row][col] = "O"

                    score = minimax(False)

                    logic.board[row][col] = ""
                    best_score = max(score, best_score)

        return best_score

    else:
        best_score = float("inf")

        for row in range(3):
            for col in range(3):
                if logic.board[row][col] == "":
                    logic.board[row][col] = "X"

                    score = minimax(True)

                    logic.board[row][col] = ""
                    best_score = min(score, best_score)

        return best_score


def computer_move():
    if logic.game_over or logic.current_player != "O":
        return

    best_score = float("-inf")
    best_move = None

    for row in range(3):
        for col in range(3):
            if logic.board[row][col] == "":
                logic.board[row][col] = "O"

                score = minimax(False)

                logic.board[row][col] = ""

                if score > best_score:
                    best_score = score
                    best_move = (row, col)

    if best_move is not None:
        row, col = best_move
        logic.play_move(row, col)
