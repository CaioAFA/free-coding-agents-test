import pytest
from snake_game.models.direction_queue import DirectionQueue
from snake_game.models.direction import Direction


class TestDirectionQueue:
    def test_queue_initialization(self):
        queue = DirectionQueue()
        assert queue.is_empty()

    def test_push_adds_direction(self):
        queue = DirectionQueue()
        queue.push(Direction.UP)
        assert not queue.is_empty()

    def test_get_next_returns_pushed_direction(self):
        queue = DirectionQueue()
        queue.push(Direction.UP)
        assert queue.get_next() == Direction.UP

    def test_get_next_removes_from_queue(self):
        queue = DirectionQueue()
        queue.push(Direction.UP)
        queue.get_next()
        assert queue.is_empty()

    def test_push_same_direction_twice_ignored(self):
        queue = DirectionQueue()
        queue.push(Direction.UP)
        queue.push(Direction.UP)
        queue.get_next()
        assert queue.is_empty()

    def test_different_directions_queued(self):
        queue = DirectionQueue()
        queue.push(Direction.UP)
        queue.push(Direction.RIGHT)
        assert queue.get_next() == Direction.UP
        assert queue.get_next() == Direction.RIGHT

    def test_peek_returns_first_without_removing(self):
        queue = DirectionQueue()
        queue.push(Direction.UP)
        queue.push(Direction.RIGHT)
        assert queue.peek() == Direction.UP
        assert queue.peek() == Direction.UP

    def test_clear_removes_all(self):
        queue = DirectionQueue()
        queue.push(Direction.UP)
        queue.push(Direction.RIGHT)
        queue.clear()
        assert queue.is_empty()

    def test_maxlen_limits_queue_size(self):
        queue = DirectionQueue(maxlen=2)
        queue.push(Direction.UP)
        queue.push(Direction.RIGHT)
        queue.push(Direction.DOWN)
        assert queue.peek() == Direction.RIGHT