from enum import Enum


class GameState(Enum):
    MENU = "menu"
    PLAYING = "playing"
    PAUSED = "paused"
    WIN = "win"
    LOSE = "lose"


class GameSettings:
    def __init__(
        self,
        speed: int = 5,
        board_size: int = 9,
        initial_snake_size: int = 3,
    ):
        self.speed = speed
        self.board_size = board_size
        self.initial_snake_size = initial_snake_size

    def speed_to_delay(self) -> int:
        return int(500 * (10 ** (-(self.speed - 1) / 9)))