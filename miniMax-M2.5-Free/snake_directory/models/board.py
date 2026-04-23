from dataclasses import dataclass


@dataclass
class Position:
    x: int
    y: int

    def __add__(self, other: 'Position') -> 'Position':
        return Position(self.x + other.x, self.y + other.y)

    def __eq__(self, other: 'Position') -> bool:
        if not isinstance(other, Position):
            return False
        return self.x == other.x and self.y == other.y

    def __hash__(self) -> int:
        return hash((self.x, self.y))


class Board:
    def __init__(self, size: int):
        self.size = size
        self.width = size
        self.height = size

    def is_valid_position(self, pos: Position) -> bool:
        return 0 <= pos.x < self.width and 0 <= pos.y < self.height

    def all_positions(self) -> list[Position]:
        return [Position(x, y) for x in range(self.width) for y in range(self.height)]

    def total_cells(self) -> int:
        return self.width * self.height

    def is_win_condition_met(self, snake_positions: list[Position]) -> bool:
        return len(snake_positions) >= self.total_cells()