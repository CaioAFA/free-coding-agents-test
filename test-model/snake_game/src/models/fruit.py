from dataclasses import dataclass
import random


@dataclass
class Fruit:
    x: int = 0
    y: int = 0

    def random_position(self, board_size: int, occupied_cells: set[tuple[int, int]]) -> None:
        available = [
            (x, y)
            for x in range(board_size)
            for y in range(board_size)
            if (x, y) not in occupied_cells
        ]
        if available:
            self.x, self.y = random.choice(available)

    def position(self) -> tuple[int, int]:
        return (self.x, self.y)