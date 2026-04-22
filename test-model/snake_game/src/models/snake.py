from enum import Enum
from dataclasses import dataclass, field


class Direction(Enum):
    UP = (0, -1)
    DOWN = (0, 1)
    LEFT = (-1, 0)
    RIGHT = (1, 0)

    @property
    def dx(self) -> int:
        return self.value[0]

    @property
    def dy(self) -> int:
        return self.value[1]

    def opposite(self) -> "Direction":
        if self == Direction.UP:
            return Direction.DOWN
        if self == Direction.DOWN:
            return Direction.UP
        if self == Direction.LEFT:
            return Direction.RIGHT
        if self == Direction.RIGHT:
            return Direction.LEFT


@dataclass
class Snake:
    body: list[tuple[int, int]] = field(default_factory=list)
    direction: Direction = Direction.RIGHT
    next_direction: Direction = field(default_factory=lambda: Direction.RIGHT)
    direction_queue: list[Direction] = field(default_factory=list)

    def __post_init__(self):
        if not self.body:
            self.body = [(0, 0)]

    @property
    def length(self) -> int:
        return len(self.body)

    @property
    def head(self) -> tuple[int, int]:
        return self.body[0]

    def set_initial_position(
        self, board_size: int, initial_size: int
    ) -> None:
        start_x = board_size // 2
        start_y = board_size // 2
        self.body = [(start_x + i, start_y) for i in range(initial_size)]
        self.direction = Direction.LEFT
        self.next_direction = Direction.LEFT
        self.direction_queue.clear()

    def move(self) -> None:
        if self.direction_queue:
            next_dir = self.direction_queue.pop(0)
            if next_dir != self.direction.opposite():
                self.next_direction = next_dir
                self.direction_queue.clear()

        self.direction = self.next_direction
        head_x, head_y = self.head
        new_head = (head_x + self.direction.dx, head_y + self.direction.dy)
        self.body.insert(0, new_head)
        self.body.pop()

    def enqueue_direction(self, new_direction: Direction) -> None:
        if new_direction == self.direction.opposite():
            return

        existing = self.direction_queue[-1] if self.direction_queue else self.next_direction
        last_queued = self.direction_queue[-1] if self.direction_queue else self.direction

        if new_direction != last_queued:
            self.direction_queue.append(new_direction)

    def grow(self) -> None:
        tail = self.body[-1]
        self.body.append(tail)

    def collides_with_self(self) -> bool:
        return self.head in self.body[1:]

    def collides_with_board(self, board_size: int) -> bool:
        x, y = self.head
        return x < 0 or x >= board_size or y < 0 or y >= board_size