import random
from settings import ROWS, COLS, CELL

def remove_random_passengers(board, count=3):
    occupied = []

    for y in range(len(board)):
        for x in range(len(board[y])):
            if board[y][x] is not None:
                occupied.append((x, y))

    selected = random.sample(
        occupied,
        min(count, len(occupied))
    )

    for x, y in selected:
        board[y][x] = None

    return len(selected)

def remove_selected_passenger(board, x, y):
    if not (0 <= y < len(board)):
        return False

    if not (0 <= x < len(board[y])):
        return False

    if board[y][x] is None:
        return False

    board[y][x] = None

    return True

def get_clicked_cell(mouse_pos, cell_size=CELL):
    x, y = mouse_pos

    if (
        0 <= x < COLS * cell_size
        and 0 <= y < ROWS * cell_size
    ):
        return x // cell_size, y // cell_size

    return None