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