from enum import Enum
from snake_directory.models.board import Position


class Direction(Enum):
    UP = (0, -1)
    DOWN = (0, 1)
    LEFT = (-1, 0)
    RIGHT = (1, 0)

    def is_opposite(self, other: 'Direction') -> bool:
        return (self == Direction.UP and other == Direction.DOWN or
                self == Direction.DOWN and other == Direction.UP or
                self == Direction.LEFT and other == Direction.RIGHT or
                self == Direction.RIGHT and other == Direction.LEFT)

    def to_vector(self) -> Position:
        return Position(self.value[0], self.value[1])


class Snake:
    def __init__(self, head: Position, length: int, direction: Direction):
        self.body: list[Position] = []
        self.direction = direction
        self._direction_queue: list[Direction] = []
        self._grow_pending = 0

        for i in range(length):
            vec = direction.to_vector()
            self.body.append(Position(head.x - i * vec.x, head.y - i * vec.y))

    def grow(self):
        self._grow_pending += 1

    def move(self):
        vec = self.direction.to_vector()
        new_head = Position(self.body[0].x + vec.x, self.body[0].y + vec.y)
        self.body.insert(0, new_head)

        if self._grow_pending > 0:
            self._grow_pending -= 1
        else:
            self.body.pop()

    def set_direction(self, new_direction: Direction):
        if new_direction.is_opposite(self.direction):
            return
        self._direction_queue.append(new_direction)
        if len(self._direction_queue) > 2:
            self._direction_queue = self._direction_queue[-2:]

    def process_direction_queue(self):
        while self._direction_queue:
            next_dir = self._direction_queue.pop(0)
            if not next_dir.is_opposite(self.direction):
                self.direction = next_dir
                break

    def get_head(self) -> Position:
        return self.body[0] if self.body else None

    def get_body_without_head(self) -> list[Position]:
        return self.body[1:] if len(self.body) > 1 else []

    def check_self_collision(self) -> bool:
        head = self.get_head()
        return head in self.body[1:]

    def reset(self, head: Position, length: int, direction: Direction):
        self.body = []
        self.direction = direction
        self._direction_queue = []
        self._grow_pending = 0

        for i in range(length):
            vec = direction.to_vector()
            self.body.append(Position(head.x - i * vec.x, head.y - i * vec.y))