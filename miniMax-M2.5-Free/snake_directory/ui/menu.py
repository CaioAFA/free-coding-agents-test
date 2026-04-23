from snake_directory.models.game_state import GameState, GamePhase
from snake_directory.models.snake import Direction


class MenuController:
    def __init__(self, game_state: GameState):
        self.game_state = game_state
        self.selected_option = 0
        self.options = ["START GAME", "SPEED", "BOARD SIZE", "INIT SNAKE SIZE"]
        self.param_options = {
            "SPEED": list(range(1, 11)),
            "BOARD SIZE": list(range(3, 19)),
            "INIT SNAKE SIZE": list(range(3, 7)),
        }

    def handle_key(self, key):
        if key == "UP":
            self.selected_option = (self.selected_option - 1) % len(self.options)
        elif key == "DOWN":
            self.selected_option = (self.selected_option + 1) % len(self.options)
        elif key == "LEFT":
            self._adjust_parameter(-1)
        elif key == "RIGHT":
            self._adjust_parameter(1)
        elif key == "ENTER":
            if self.selected_option == 0:
                self.game_state.set_phase(GamePhase.PLAYING)
                self.game_state.reset_for_new_game()
                return "START"
        return None

    def _adjust_parameter(self, delta: int):
        option = self.options[self.selected_option]
        if option == "SPEED":
            new_val = self.game_state.speed + delta
            self.game_state.speed = max(1, min(10, new_val))
        elif option == "BOARD SIZE":
            new_val = self.game_state.board_size + delta
            new_val = max(3, min(18, new_val))
            if new_val <= self.game_state.initial_snake_size:
                new_val = self.game_state.initial_snake_size + 1
            self.game_state.board_size = new_val
        elif option == "INIT SNAKE SIZE":
            new_val = self.game_state.initial_snake_size + delta
            new_val = max(3, min(6, new_val))
            if new_val >= self.game_state.board_size:
                new_val = self.game_state.board_size - 1
            self.game_state.initial_snake_size = new_val

    def get_speed_display(self) -> str:
        return str(self.game_state.speed)

    def get_board_size_display(self) -> str:
        return f"{self.game_state.board_size}x{self.game_state.board_size}"

    def get_snake_size_display(self) -> str:
        return str(self.game_state.initial_snake_size)

    def get_selected_option(self) -> int:
        return self.selected_option

    def get_options(self) -> list:
        return self.options