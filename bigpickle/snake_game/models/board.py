import random
from typing import Set, Tuple


class Board:
    def __init__(self, size: int = 9):
        self.size = size
        self.fruit_position: Tuple[int, int] = (0, 0)

    def spawn_fruit(self, occupied: Set[Tuple[int, int]] = None):
        if occupied is None:
            occupied = set()
        fruit = None
        while fruit is None or fruit in occupied:
            fruit = (
                random.randint(0, self.size - 1),
                random.randint(0, self.size - 1),
            )
        self.fruit_position = fruit
        return fruit

    def is_position_occupied(self, pos: Tuple[int, int], snake_positions: set) -> bool:
        return pos in snake_positions