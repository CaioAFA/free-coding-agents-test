from typing import List, Tuple
from snake_game.models.direction import Direction
from snake_game.models.board import Board


class Snake:
    def __init__(
        self,
        board: Board,
        initial_length: int = 3,
    ):
        self.board = board
        self.positions: List[Tuple[int, int]] = []
        self.direction = Direction.RIGHT
        self.growth_pending = 0
        self._initialize(initial_length)

    def _initialize(self, length: int):
        board_size = self.board.size
        start_y = board_size // 2
        start_x = (board_size - length) // 2
        for i in range(length):
            self.positions.append((start_x + i, start_y))
        self.direction = Direction.UP

    @property
    def head(self) -> Tuple[int, int]:
        return self.positions[0]

    @property
    def body(self) -> List[Tuple[int, int]]:
        return self.positions[1:]

    def grows_by_one(self):
        self.growth_pending += 1

    def move(self):
        head_x, head_y = self.head
        new_head = (
            head_x + self.direction.dx,
            head_y + self.direction.dy,
        )
        self.positions.insert(0, new_head)
        if self.growth_pending > 0:
            self.growth_pending -= 1
        else:
            self.positions.pop()

    def collides_with_self(self) -> bool:
        return self.head in self.body

    def collides_with_wall(self) -> bool:
        x, y = self.head
        return x < 0 or y < 0 or x >= self.board.size or y >= self.board.size

    def collides_with_fruit(self) -> bool:
        return self.head == self.board.fruit_position

    def fill_board(self) -> bool:
        return len(self.positions) == self.board.size * self.board.size