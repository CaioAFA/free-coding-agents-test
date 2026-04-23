import pytest
from snake_directory.models.snake import Snake, Direction
from snake_directory.models.board import Position


class TestDirection:
    def test_direction_values(self):
        assert Direction.UP == Direction.UP
        assert Direction.DOWN != Direction.UP
        assert Direction.LEFT != Direction.RIGHT

    def test_is_opposite(self):
        assert Direction.UP.is_opposite(Direction.DOWN) is True
        assert Direction.DOWN.is_opposite(Direction.UP) is True
        assert Direction.LEFT.is_opposite(Direction.RIGHT) is True
        assert Direction.RIGHT.is_opposite(Direction.LEFT) is True
        assert Direction.UP.is_opposite(Direction.LEFT) is False
        assert Direction.UP.is_opposite(Direction.UP) is False

    def test_to_vector(self):
        assert Direction.UP.to_vector() == Position(0, -1)
        assert Direction.DOWN.to_vector() == Position(0, 1)
        assert Direction.LEFT.to_vector() == Position(-1, 0)
        assert Direction.RIGHT.to_vector() == Position(1, 0)


class TestSnake:
    def test_initial_snake(self):
        snake = Snake(Position(5, 5), 3, Direction.RIGHT)
        assert len(snake.body) == 3
        assert snake.body[0] == Position(5, 5)
        assert snake.body[1] == Position(4, 5)
        assert snake.body[2] == Position(3, 5)
        assert snake.direction == Direction.RIGHT

    def test_grow_pending_increments(self):
        snake = Snake(Position(5, 5), 3, Direction.RIGHT)
        assert snake._grow_pending == 0
        snake.grow()
        assert snake._grow_pending == 1

    def test_grow_increases_length_on_move(self):
        snake = Snake(Position(5, 5), 3, Direction.RIGHT)
        snake.grow()
        snake.move()
        assert len(snake.body) == 4

    def test_move_updates_position(self):
        snake = Snake(Position(5, 5), 3, Direction.RIGHT)
        old_head = snake.body[0]
        snake.move()
        new_head = snake.body[0]
        assert new_head == old_head + Position(1, 0)

    def test_move_grows_when_eating(self):
        snake = Snake(Position(5, 5), 3, Direction.RIGHT)
        snake.grow()
        snake.move()
        assert len(snake.body) == 4

    def test_set_direction_blocks_180_turn(self):
        snake = Snake(Position(5, 5), 3, Direction.RIGHT)
        snake.set_direction(Direction.LEFT)
        assert snake.direction == Direction.RIGHT

    def test_set_direction_adds_to_queue(self):
        snake = Snake(Position(5, 5), 3, Direction.RIGHT)
        snake.set_direction(Direction.UP)
        assert len(snake._direction_queue) == 1
        assert snake.direction == Direction.RIGHT

    def test_process_direction_queue_applies(self):
        snake = Snake(Position(5, 5), 3, Direction.RIGHT)
        snake.set_direction(Direction.UP)
        snake.process_direction_queue()
        assert snake.direction == Direction.UP

    def test_set_direction_queued(self):
        snake = Snake(Position(5, 5), 3, Direction.RIGHT)
        snake.set_direction(Direction.UP)
        snake.set_direction(Direction.LEFT)
        assert len(snake._direction_queue) == 1
        snake.process_direction_queue()
        assert len(snake._direction_queue) == 0

    def test_process_direction_queue_empty(self):
        snake = Snake(Position(5, 5), 3, Direction.RIGHT)
        initial_dir = snake.direction
        snake.process_direction_queue()
        assert snake.direction == initial_dir

    def test_get_head(self):
        snake = Snake(Position(5, 5), 3, Direction.RIGHT)
        assert snake.get_head() == Position(5, 5)

    def test_get_body_without_head(self):
        snake = Snake(Position(5, 5), 3, Direction.RIGHT)
        body_without_head = snake.get_body_without_head()
        assert len(body_without_head) == 2

    def test_check_self_collision_no_collision(self):
        snake = Snake(Position(5, 5), 3, Direction.RIGHT)
        assert snake.check_self_collision() is False

    def test_check_self_collision_with_collision(self):
        snake = Snake(Position(5, 5), 4, Direction.RIGHT)
        snake.body = [Position(5, 5), Position(5, 5), Position(5, 4)]
        assert snake.check_self_collision() is True

    def test_reset(self):
        snake = Snake(Position(5, 5), 3, Direction.RIGHT)
        snake.grow()
        snake.grow()
        snake.reset(Position(3, 3), 4, Direction.UP)
        assert len(snake.body) == 4
        assert snake.direction == Direction.UP
        assert snake.get_head() == Position(3, 3)