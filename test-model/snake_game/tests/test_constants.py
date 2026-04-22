import pytest
from snake_game.src.constants import (
    WINDOW_WIDTH,
    WINDOW_HEIGHT,
    FPS,
    MIN_BOARD_SIZE,
    MAX_BOARD_SIZE,
    MIN_SNAKE_SPEED,
    MAX_SNAKE_SPEED,
    MIN_INITIAL_SNAKE_SIZE,
    MAX_INITIAL_SNAKE_SIZE,
    DEFAULT_BOARD_SIZE,
    DEFAULT_SNAKE_SPEED,
    DEFAULT_INITIAL_SNAKE_SIZE,
    get_tick_delay,
    get_cell_size,
)


class TestConstants:
    def test_window_size(self):
        assert WINDOW_WIDTH == 600
        assert WINDOW_HEIGHT == 600

    def test_fps(self):
        assert FPS == 60

    def test_board_size_bounds(self):
        assert MIN_BOARD_SIZE == 9
        assert MAX_BOARD_SIZE == 18
        assert DEFAULT_BOARD_SIZE == 12

    def test_speed_bounds(self):
        assert MIN_SNAKE_SPEED == 1
        assert MAX_SNAKE_SPEED == 10
        assert DEFAULT_SNAKE_SPEED == 5

    def test_initial_size_bounds(self):
        assert MIN_INITIAL_SNAKE_SIZE == 3
        assert MAX_INITIAL_SNAKE_SIZE == 6
        assert DEFAULT_INITIAL_SNAKE_SIZE == 3

    def test_get_tick_delay(self):
        assert get_tick_delay(1) == 182
        assert get_tick_delay(5) == 110
        assert get_tick_delay(10) == 20

    def test_get_cell_size(self):
        assert get_cell_size(9) == 66
        assert get_cell_size(12) == 50
        assert get_cell_size(18) == 33