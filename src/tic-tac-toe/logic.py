
from ui import current_player, game_over, winner, board, CELL_SIZE

def check_winner():
    #rows and columns
    for i in range(3):
        if board[i][0] == board[i][1] == board[i][2] != "":
            return board[i][0]

        if board[0][i] == board[1][i] == board[2][i] != "":
            return board[0][i]
    #digonals
    if board[0][0] == board[1][1] == board[2][2] != "":
        return board[0][0]

    if board[0][2] == board[1][1] == board[2][0] != "":
        return board[0][2]

    return None

def handle_click(position):
    global current_player, winner, game_over
    if game_over:
        return

    x, y = position

    # Ignore clicks outside the board
    if not (30 <= x < 570 and 80 <= y < 620):
        return

    col = (x - 30) // CELL_SIZE
    row = (y - 80) // CELL_SIZE

    if board[row][col] != "":
        return

    board[row][col] = current_player

    winner = check_winner()

    if winner:
        game_over = True
    elif all(cell != "" for line in board for cell in line):
        game_over = True
    else:
        current_player = "O" if current_player == "X" else "X"

def restart_game():
    global board, current_player, winner, game_over

    board = [["" for _ in range(3)] for _ in range(3)]
    current_player = "X"
    winner = None
    game_over = False


def main():
    # Main game loop
    clock = pygame.time.Clock()
    running = True

    while running:
        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                running = False

            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    handle_click(event.pos)

            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    restart_game()

                elif event.key == pygame.K_ESCAPE:
                    running = False

        draw_board()
        pygame.display.flip()
        clock.tick(60)

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
