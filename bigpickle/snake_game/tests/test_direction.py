import pytest
from snake_game.models.direction import Direction


class TestDirection:
    def test_up_has_correct_deltas(self):
        assert Direction.UP.dx == 0
        assert Direction.UP.dy == -1

    def test_down_has_correct_deltas(self):
        assert Direction.DOWN.dx == 0
        assert Direction.DOWN.dy == 1

    def test_left_has_correct_deltas(self):
        assert Direction.LEFT.dx == -1
        assert Direction.LEFT.dy == 0

    def test_right_has_correct_deltas(self):
        assert Direction.RIGHT.dx == 1
        assert Direction.RIGHT.dy == 0

    def test_up_is_opposite_of_down(self):
        assert Direction.UP.is_opposite(Direction.DOWN)
        assert Direction.DOWN.is_opposite(Direction.UP)

    def test_left_is_opposite_of_right(self):
        assert Direction.LEFT.is_opposite(Direction.RIGHT)
        assert Direction.RIGHT.is_opposite(Direction.LEFT)

    def test_same_direction_is_not_opposite(self):
        assert not Direction.UP.is_opposite(Direction.UP)
        assert not Direction.DOWN.is_opposite(Direction.DOWN)
        assert not Direction.LEFT.is_opposite(Direction.LEFT)
        assert not Direction.RIGHT.is_opposite(Direction.RIGHT)