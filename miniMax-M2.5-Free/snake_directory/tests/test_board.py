import pytest
from snake_directory.models.board import Board, Position


class TestPosition:
    def test_position_equality(self):
        p1 = Position(5, 5)
        p2 = Position(5, 5)
        assert p1 == p2

    def test_position_inequality(self):
        p1 = Position(5, 5)
        p2 = Position(5, 6)
        assert p1 != p2

    def test_position_addition(self):
        p1 = Position(5, 5)
        p2 = Position(1, -1)
        result = p1 + p2
        assert result.x == 6
        assert result.y == 4


class TestBoard:
    def test_default_size(self):
        board = Board(10)
        assert board.size == 10
        assert board.width == 10
        assert board.height == 10

    def test_custom_size(self):
        board = Board(15)
        assert board.size == 15

    def test_is_valid_position(self):
        board = Board(10)
        assert board.is_valid_position(Position(0, 0)) is True
        assert board.is_valid_position(Position(9, 9)) is True
        assert board.is_valid_position(Position(-1, 5)) is False
        assert board.is_valid_position(Position(5, -1)) is False
        assert board.is_valid_position(Position(10, 5)) is False
        assert board.is_valid_position(Position(5, 10)) is False

    def test_all_positions(self):
        board = Board(3)
        positions = board.all_positions()
        assert len(positions) == 9
        assert Position(0, 0) in positions
        assert Position(2, 2) in positions

    def test_total_cells(self):
        board = Board(10)
        assert board.total_cells() == 100

    def test_is_win_condition_not_met(self):
        board = Board(3)
        snake_positions = [Position(0, 0), Position(0, 1)]
        assert board.is_win_condition_met(snake_positions) is False

    def test_is_win_condition_met(self):
        board = Board(3)
        snake_positions = [
            Position(0, 0), Position(0, 1), Position(0, 2),
            Position(1, 0), Position(1, 1), Position(1, 2),
            Position(2, 0), Position(2, 1), Position(2, 2)
        ]
        assert board.is_win_condition_met(snake_positions) is True

    def test_is_win_condition_partial(self):
        board = Board(2)
        snake_positions = [Position(0, 0), Position(0, 1), Position(1, 0)]
        assert board.is_win_condition_met(snake_positions) is False