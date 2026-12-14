
board = [["" for _ in range(3)] for _ in range(3)]
current_player = "X"
game_over = False
winner = None


def check_winner():
    for index in range(3):
        if board[index][0] == board[index][1] == board[index][2] != "":
            return board[index][0]

        if board[0][index] == board[1][index] == board[2][index] != "":
            return board[0][index]

    if board[0][0] == board[1][1] == board[2][2] != "":
        return board[0][0]

    if board[0][2] == board[1][1] == board[2][0] != "":
        return board[0][2]

    return None


def play_move(row, col):
    global current_player, winner, game_over

    if game_over or not (0 <= row < 3 and 0 <= col < 3):
        return False
    if board[row][col] != "":
        return False

    board[row][col] = current_player
    winner = check_winner()

    if winner or all(cell != "" for line in board for cell in line):
        game_over = True
    else:
        current_player = "O" if current_player == "X" else "X"

    return True

def restart_game():
    global board, current_player, winner, game_over

    board = [["" for _ in range(3)] for _ in range(3)]
    current_player = "X"
    winner = None
    game_over = False
