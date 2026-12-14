
import pygame


pygame.init()


WIDTH = 600
HEIGHT = 750

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Tic Tac Toe")


BOARD_X = 30
BOARD_Y = 80
BOARD_SIZE = 540
CELL_SIZE = 180


BACKGROUND = (20, 30, 45)
CELL_COLOR = (36, 52, 73)
X_COLOR = (80, 200, 240)
O_COLOR = (250, 180, 90)
WHITE = (255, 255, 255)
BUTTON_COLOR = (60, 110, 180)
GRAY = (170, 184, 200)


title_font = pygame.font.SysFont("arial", 36, bold=True)
status_font = pygame.font.SysFont("arial", 25)
button_font = pygame.font.SysFont("arial", 20)
small_font = pygame.font.SysFont("arial", 14)


board = [["" for _ in range(3)] for _ in range(3)]
current_player = "X"
game_over = False
winner = None


restart_button = pygame.Rect(190, 675, 220, 45)



def draw_text(text, font, color, y):
    text_surface = font.render(text, True, color)

    text_rect = text_surface.get_rect(
        center=(WIDTH // 2, y)
    )

    screen.blit(text_surface, text_rect)


# Draw the game board
def draw_board(game):

    screen.fill(BACKGROUND)

    # Game title
    draw_text("TIC TAC TOE", title_font, WHITE, 40)

    # Draw nine cells
    for row in range(3):
        for col in range(3):

            x = BOARD_X + col * CELL_SIZE
            y = BOARD_Y + row * CELL_SIZE

            cell = pygame.Rect(
                x + 5,
                y + 5,
                CELL_SIZE - 10,
                CELL_SIZE - 10
            )

            pygame.draw.rect(
                screen,
                CELL_COLOR,
                cell,
                border_radius=12
            )

    draw_symbols(game.board)
    draw_status(game)
    draw_restart_button()


# Draw X and O symbols
def draw_symbols(game_board):

    for row in range(3):
        for col in range(3):

            symbol = game_board[row][col]

            center_x = (
                BOARD_X + col * CELL_SIZE + CELL_SIZE // 2
            )

            center_y = (
                BOARD_Y + row * CELL_SIZE + CELL_SIZE // 2
            )

            if symbol == "X":

                offset = 40

                pygame.draw.line(
                    screen,
                    X_COLOR,
                    (center_x - offset, center_y - offset),
                    (center_x + offset, center_y + offset),
                    10
                )

                pygame.draw.line(
                    screen,
                    X_COLOR,
                    (center_x + offset, center_y - offset),
                    (center_x - offset, center_y + offset),
                    10
                )

            elif symbol == "O":

                pygame.draw.circle(
                    screen,
                    O_COLOR,
                    (center_x, center_y),
                    45,
                    10
                )


# Display current turn or game result
def draw_status(game):

    if game.game_over:

        if game.winner:
            message = f"Player {game.winner} wins!"

            color = (
                X_COLOR if game.winner == "X"
                else O_COLOR
            )

        else:
            message = "It's a draw!"
            color = WHITE

    else:
        message = f"Player {game.current_player}'s turn"

        color = (
            X_COLOR if game.current_player == "X"
            else O_COLOR
        )

    draw_text(message, status_font, color, 645)



def draw_restart_button():

    pygame.draw.rect(
        screen,
        BUTTON_COLOR,
        restart_button,
        border_radius=10
    )

    draw_text(
        "Restart Game",
        button_font,
        WHITE,
        restart_button.centery
    )

    draw_text(
        "R to restart | ESC to exit",
        small_font,
        GRAY,
        735
    )


# Main game 
def main():

    import logic
    import min_max

    clock = pygame.time.Clock()
    running = True

    while running:

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                running = False

            elif event.type == pygame.MOUSEBUTTONDOWN:

                if event.button == 1:

                    if restart_button.collidepoint(event.pos):
                        logic.restart_game()

                    elif 30 <= event.pos[0] < 570 and 80 <= event.pos[1] < 620:
                        col = (event.pos[0] - 30) // CELL_SIZE
                        row = (event.pos[1] - 80) // CELL_SIZE
                        if logic.play_move(row, col) and not logic.game_over:
                            min_max.computer_move()

            elif event.type == pygame.KEYDOWN:

                if event.key == pygame.K_r:
                    logic.restart_game()

                elif event.key == pygame.K_ESCAPE:
                    running = False

        draw_board(logic)

        pygame.display.flip()
        clock.tick(60)

    pygame.quit()


if __name__ == "__main__":
    main()
