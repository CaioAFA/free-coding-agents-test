from enum import Enum


class GamePhase(Enum):
    MENU = "menu"
    PLAYING = "playing"
    PAUSED = "paused"
    WIN = "win"
    LOSE = "lose"


class GameState:
    def __init__(self):
        self.phase = GamePhase.MENU
        self.speed = 5
        self.board_size = 10
        self.initial_snake_size = 3
        self.score = 0
        self.game_over_timer = None

    def set_phase(self, phase: GamePhase):
        self.phase = phase

    def set_parameters(self, speed: int = 5, board_size: int = 10, initial_snake_size: int = 3):
        self.speed = max(1, min(10, speed))
        self.board_size = max(3, min(18, board_size))
        self.initial_snake_size = max(3, min(6, initial_snake_size))
        if self.initial_snake_size >= self.board_size * self.board_size:
            self.initial_snake_size = min(self.board_size * self.board_size - 1, 6)

    def reset_for_new_game(self):
        self.score = 0
        self.game_over_timer = None

    def transition_to_menu(self):
        self.phase = GamePhase.MENU
        self.score = 0
        self.game_over_timer = None

    def set_game_over_timer(self, milliseconds: int):
        self.game_over_timer = milliseconds

    def decrease_game_over_timer(self, delta: int):
        if self.game_over_timer is not None:
            self.game_over_timer = max(0, self.game_over_timer - delta)

    def is_game_over_timer_done(self) -> bool:
        return self.game_over_timer is not None and self.game_over_timer <= 0