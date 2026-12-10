from src.board import Board


def make_clean_board(rows: int = 3, cols: int = 3) -> Board:
    """Tworzy planszę bez losowych min, żeby łatwo testować konkretne układy."""
    board = Board(rows=rows, cols=cols, mines_count=0)
    for r in range(rows):
        for c in range(cols):
            board.grid[r][c].is_mine = False
            board.grid[r][c].is_revealed = False
            board.grid[r][c].is_flagged = False
            board.grid[r][c].neighbor_mines = 0
    board.game_over = False
    board.victory = False
    return board


def test_reveal_mine_sets_game_over():
    board = make_clean_board(3, 3)
    board.grid[1][1].is_mine = True
    board._calculate_neighbors()

    board.reveal_cell(1, 1)

    assert board.grid[1][1].is_revealed is True
    assert board.game_over is True
    assert board.victory is False


def test_flood_fill_reveals_connected_zeros_and_border_numbers():
    board = make_clean_board(3, 3)
    # Mina w prawym dolnym rogu (2, 2)
    board.grid[2][2].is_mine = True
    board._calculate_neighbors()

    # Kliknięcie w lewy górny róg (0, 0) ma 0 min wokół -> odsłoni sąsiadów
    board.reveal_cell(0, 0)

    assert board.grid[0][0].is_revealed is True
    assert board.grid[0][1].is_revealed is True
    assert board.grid[1][0].is_revealed is True
    assert board.grid[1][1].is_revealed is True
    # Pole (2, 2) to mina, więc nie powinno zostać odkryte przez flood fill
    assert board.grid[2][2].is_revealed is False


def test_reveal_all_safe_cells_sets_victory():
    board = make_clean_board(2, 2)
    board.grid[0][0].is_mine = True
    board._calculate_neighbors()

    board.reveal_cell(0, 1)
    board.reveal_cell(1, 0)
    board.reveal_cell(1, 1)

    assert board.victory is True
    assert board.game_over is False
