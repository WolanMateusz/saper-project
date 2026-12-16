import pygame
from src.board import Board


# Ustawienia planszy i wygladu
ROWS = 9
COLS = 9
MINES = 10
CELL_SIZE = 40
MARGIN = 2

# Kolory
BG_COLOR = (40, 44, 52)
HIDDEN_COLOR = (120, 130, 145)
REVEALED_COLOR = (220, 224, 230)
MINE_COLOR = (210, 50, 50)
FLAG_COLOR = (230, 140, 20)
TEXT_DARK = (25, 25, 30)
BANNER_BG = (20, 22, 26)

NUMBER_COLORS = {
    1: (25, 118, 210),
    2: (56, 142, 60),
    3: (211, 47, 47),
    4: (123, 31, 162),
    5: (255, 143, 0),
    6: (0, 131, 143),
    7: (55, 71, 79),
    8: (0, 0, 0),
}


def get_cell_from_mouse(pos):   # Zamienia wspolrzedne klikniecia (x, y) na indeksy (row, col) planszy
    x, y = pos
    col = x // CELL_SIZE
    row = y // CELL_SIZE

    if 0 <= row < ROWS and 0 <= col < COLS:
        return row, col
    return None


def draw_board(screen, board, font):   # Rysuje wszystkie pola planszy na ekranie.
    screen.fill(BG_COLOR)

    for r in range(board.rows):
        for c in range(board.cols):
            cell = board.grid[r][c]
            rect = pygame.Rect(
                c * CELL_SIZE + MARGIN,
                r * CELL_SIZE + MARGIN,
                CELL_SIZE - 2 * MARGIN,
                CELL_SIZE - 2 * MARGIN,
            )

            if cell.is_revealed:
                if cell.is_mine:
                    pygame.draw.rect(screen, MINE_COLOR, rect, border_radius=4)
                    pygame.draw.circle(screen, TEXT_DARK, rect.center, CELL_SIZE // 5)
                else:
                    pygame.draw.rect(screen, REVEALED_COLOR, rect, border_radius=4)
                    if cell.neighbor_mines > 0:
                        color = NUMBER_COLORS.get(cell.neighbor_mines, TEXT_DARK)
                        text = font.render(str(cell.neighbor_mines), True, color)
                        text_rect = text.get_rect(center=rect.center)
                        screen.blit(text, text_rect)
            else:
                pygame.draw.rect(screen, HIDDEN_COLOR, rect, border_radius=4)
                if cell.is_flagged:
                    pygame.draw.circle(screen, FLAG_COLOR, rect.center, CELL_SIZE // 5)

def draw_end_message(screen, message, font):
    """Rysuje prosty pasek informujący o końcu gry."""
    banner = pygame.Rect(0, screen.get_height() // 2 - 25, screen.get_width(), 50)
    pygame.draw.rect(screen, BANNER_BG, banner)
    text = font.render(message, True, (255, 255, 255))
    text_rect = text.get_rect(center=banner.center)
    screen.blit(text, text_rect)


def run_game():
    pygame.init()
    width = COLS * CELL_SIZE
    height = ROWS * CELL_SIZE
    screen = pygame.display.set_mode((width, height))
    pygame.display.set_caption("Saper")

    clock = pygame.time.Clock()
    font = pygame.font.SysFont("arial", 22, bold=True)
    banner_font = pygame.font.SysFont("arial", 24, bold=True)

    board = Board(rows=ROWS, cols=COLS, mines_count=MINES)
    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            elif event.type == pygame.MOUSEBUTTONDOWN:
                coords = get_cell_from_mouse(event.pos)
                if coords is not None:
                    row, col = coords
                    if event.button == 1:
                        board.reveal_cell(row, col)
                    elif event.button == 3:
                        board.toggle_flag(row, col)

        draw_board(screen, board, font)

        if board.game_over:
            draw_end_message(screen, "Koniec gry - trafiles na mine!", banner_font)
        elif board.victory:
            draw_end_message(screen, "Wygrana! Wszystkie bezpieczne pola odkryte!", banner_font)

        pygame.display.flip()
        clock.tick(60)

    pygame.quit()


if __name__ == "__main__":
    run_game()
