import pytest
from snake_game.models.snake import Snake
from snake_game.models.board import Board
from snake_game.models.direction import Direction


class TestSnake:
    def test_snake_initialization(self):
        board = Board(9)
        snake = Snake(board, 3)
        assert len(snake.positions) == 3
        assert snake.direction == Direction.UP

    def test_snake_default_length(self):
        board = Board(9)
        snake = Snake(board)
        assert len(snake.positions) == 3

    def test_snake_head_is_first_position(self):
        board = Board(9)
        snake = Snake(board, 4)
        assert snake.head == snake.positions[0]

    def test_snake_body_is_all_but_head(self):
        board = Board(9)
        snake = Snake(board, 4)
        assert snake.body == snake.positions[1:]

    def test_snake_grows_by_one(self):
        board = Board(9)
        snake = Snake(board, 3)
        initial_length = len(snake.positions)
        snake.grows_by_one()
        snake.move()
        assert len(snake.positions) == initial_length + 1

    def test_snake_without_growth_does_not_change_length_on_move(self):
        board = Board(9)
        snake = Snake(board, 3)
        initial_length = len(snake.positions)
        snake.move()
        assert len(snake.positions) == initial_length

    def test_snake_move_changes_head(self):
        board = Board(9)
        snake = Snake(board, 3)
        old_head = snake.head
        snake.direction = Direction.RIGHT
        snake.move()
        assert snake.head != old_head

    def test_snake_collides_with_self_after_180_turn(self):
        board = Board(9)
        snake = Snake(board, 4)
        snake.direction = Direction.RIGHT
        snake.move()
        snake.direction = Direction.LEFT
        snake.move()
        assert snake.collides_with_self()

    def test_snake_collides_with_wall_at_left_boundary(self):
        board = Board(5)
        snake = Snake(board, 3)
        snake.positions = [(0, 2), (1, 2), (2, 2)]
        snake.direction = Direction.LEFT
        snake.move()
        assert snake.collides_with_wall()

    def test_snake_collides_with_wall_at_right_boundary(self):
        board = Board(5)
        snake = Snake(board, 3)
        snake.positions = [(4, 2), (3, 2), (2, 2)]
        snake.direction = Direction.RIGHT
        snake.move()
        assert snake.collides_with_wall()

    def test_snake_collides_with_wall_at_top_boundary(self):
        board = Board(5)
        snake = Snake(board, 3)
        snake.positions = [(2, 0), (2, 1), (2, 2)]
        snake.direction = Direction.UP
        snake.move()
        assert snake.collides_with_wall()

    def test_snake_collides_with_wall_at_bottom_boundary(self):
        board = Board(5)
        snake = Snake(board, 3)
        snake.positions = [(2, 4), (2, 3), (2, 2)]
        snake.direction = Direction.DOWN
        snake.move()
        assert snake.collides_with_wall()

    def test_snake_fill_board_returns_true_when_full(self):
        board = Board(3)
        snake = Snake(board, 1)
        snake.positions = [(0, 0), (0, 1), (0, 2), (1, 2), (1, 1), (1, 0), (2, 0), (2, 1), (2, 2)]
        assert snake.fill_board()

    def test_snake_fill_board_returns_false_when_not_full(self):
        board = Board(9)
        snake = Snake(board, 3)
        assert not snake.fill_board()