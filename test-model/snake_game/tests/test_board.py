import pytest
from snake_game.src.models.board import Board


class TestBoard:
    def test_default_size(self):
        board = Board()
        assert board.size == 12

    def test_total_cells(self):
        board = Board(size=10)
        assert board.total_cells == 100

    def test_is_valid_size(self):
        board = Board()
        assert board.is_valid_size(9) is True
        assert board.is_valid_size(18) is True
        assert board.is_valid_size(8) is False
        assert board.is_valid_size(19) is False

    def test_is_valid_initial_size(self):
        board = Board()
        assert board.is_valid_initial_size(3, 10) is True
        assert board.is_valid_initial_size(9, 10) is True
        assert board.is_valid_initial_size(2, 10) is False
        assert board.is_valid_initial_size(10, 10) is False
        assert board.is_valid_initial_size(3, 5) is True
        assert board.is_valid_initial_size(5, 5) is False