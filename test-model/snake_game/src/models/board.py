from dataclasses import dataclass


@dataclass
class Board:
    size: int = 12

    @property
    def total_cells(self) -> int:
        return self.size * self.size

    def is_valid_size(self, size: int, min_size: int = 9, max_size: int = 18) -> bool:
        return min_size <= size <= max_size

    def is_valid_initial_size(
        self, initial_size: int, board_size: int, min_initial: int = 3, max_initial: int = 6
    ) -> bool:
        return min_initial <= initial_size < board_size