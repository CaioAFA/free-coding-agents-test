WINDOW_WIDTH = 600
WINDOW_HEIGHT = 600
FPS = 60

MIN_BOARD_SIZE = 9
MAX_BOARD_SIZE = 18
DEFAULT_BOARD_SIZE = 12

MIN_SNAKE_SPEED = 1
MAX_SNAKE_SPEED = 10
DEFAULT_SNAKE_SPEED = 5

MIN_INITIAL_SNAKE_SIZE = 3
MAX_INITIAL_SNAKE_SIZE = 6
DEFAULT_INITIAL_SNAKE_SIZE = 3


def get_tick_delay(speed: int) -> int:
    return 200 - (speed * 18)


def get_cell_size(board_size: int) -> int:
    return WINDOW_WIDTH // board_size