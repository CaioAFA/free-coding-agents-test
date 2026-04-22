import pytest
from snake_game.models.board import Board


class TestBoard:
    def test_board_default_size(self):
        board = Board()
        assert board.size == 9

    def test_board_custom_size(self):
        board = Board(15)
        assert board.size == 15

    def test_spawn_fruit_returns_valid_position(self):
        board = Board(9)
        fruit = board.spawn_fruit()
        x, y = fruit
        assert 0 <= x < 9
        assert 0 <= y < 9

    def test_spawn_fruit_avoids_occupied_positions(self):
        board = Board(9)
        occupied = {(3, 3), (4, 3), (5, 3)}
        fruit = board.spawn_fruit(occupied)
        assert fruit not in occupied

    def test_is_position_occupied(self):
        board = Board(9)
        occupied = {(3, 3), (4, 3)}
        assert board.is_position_occupied((3, 3), occupied)
        assert not board.is_position_occupied((5, 5), occupied)