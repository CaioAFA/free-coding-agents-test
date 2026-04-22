import pytest
from snake_game.src.models.snake import Snake, Direction


class TestSnake:
    def test_initial_position_default(self):
        snake = Snake()
        assert snake.body == [(0, 0)]
        assert snake.direction == Direction.RIGHT

    def test_set_initial_position(self):
        snake = Snake()
        snake.set_initial_position(12, 3)
        assert len(snake.body) == 3
        assert snake.direction == Direction.LEFT

    def test_length(self):
        snake = Snake()
        snake.body = [(0, 0), (1, 0), (2, 0)]
        assert snake.length == 3

    def test_head(self):
        snake = Snake()
        snake.body = [(5, 5), (4, 5), (3, 5)]
        assert snake.head == (5, 5)

    def test_move(self):
        snake = Snake()
        snake.body = [(5, 5), (4, 5), (3, 5)]
        snake.direction = Direction.RIGHT
        snake.next_direction = Direction.RIGHT
        snake.move()
        assert snake.body[0] == (6, 5)
        assert snake.body[-1] == (4, 5)

    def test_grow(self):
        snake = Snake()
        snake.body = [(5, 5), (4, 5)]
        snake.grow()
        assert snake.length == 3

    def test_collides_with_self(self):
        snake = Snake()
        snake.body = [(5, 5), (4, 5), (5, 5)]
        assert snake.collides_with_self() is True

    def test_collides_with_self_false(self):
        snake = Snake()
        snake.body = [(5, 5), (4, 5), (3, 5)]
        assert snake.collides_with_self() is False

    def test_collides_with_board_outside(self):
        snake = Snake()
        snake.body = [(-1, 0)]
        assert snake.collides_with_board(10) is True

    def test_collides_with_board_inside(self):
        snake = Snake()
        snake.body = [(5, 5)]
        assert snake.collides_with_board(10) is False

    def test_direction_opposite(self):
        assert Direction.UP.opposite() == Direction.DOWN
        assert Direction.DOWN.opposite() == Direction.UP
        assert Direction.LEFT.opposite() == Direction.RIGHT
        assert Direction.RIGHT.opposite() == Direction.LEFT

    def test_enqueue_direction_single(self):
        snake = Snake()
        snake.direction = Direction.RIGHT
        snake.enqueue_direction(Direction.UP)
        assert Direction.UP in snake.direction_queue

    def test_enqueue_direction_queue_multiple_valid(self):
        snake = Snake()
        snake.direction = Direction.RIGHT
        snake.enqueue_direction(Direction.UP)
        snake.enqueue_direction(Direction.DOWN)
        assert len(snake.direction_queue) == 2

    def test_enqueue_direction_prevents_180(self):
        snake = Snake()
        snake.direction = Direction.RIGHT
        snake.enqueue_direction(Direction.LEFT)
        assert snake.next_direction == Direction.RIGHT
        assert len(snake.direction_queue) == 0

    def test_move_applies_queue(self):
        snake = Snake()
        snake.body = [(5, 5), (4, 5), (3, 5)]
        snake.direction = Direction.RIGHT
        snake.next_direction = Direction.RIGHT
        snake.direction_queue = [Direction.UP]
        snake.move()
        assert snake.direction == Direction.UP
        assert len(snake.direction_queue) == 0