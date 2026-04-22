import pytest
from snake_game.models.game_state import GameState, GameSettings


class TestGameState:
    def test_game_state_enum_values(self):
        assert GameState.MENU.value == "menu"
        assert GameState.PLAYING.value == "playing"
        assert GameState.PAUSED.value == "paused"
        assert GameState.WIN.value == "win"
        assert GameState.LOSE.value == "lose"


class TestGameSettings:
    def test_default_values(self):
        settings = GameSettings()
        assert settings.speed == 5
        assert settings.board_size == 9
        assert settings.initial_snake_size == 3

    def test_custom_values(self):
        settings = GameSettings(speed=8, board_size=15, initial_snake_size=5)
        assert settings.speed == 8
        assert settings.board_size == 15
        assert settings.initial_snake_size == 5

    def test_speed_to_delay_for_speed_1(self):
        settings = GameSettings(speed=1)
        delay = settings.speed_to_delay()
        assert 450 <= delay <= 550

    def test_speed_to_delay_for_speed_10(self):
        settings = GameSettings(speed=10)
        delay = settings.speed_to_delay()
        assert 40 <= delay <= 60

    def test_higher_speed_lower_delay(self):
        slow_settings = GameSettings(speed=1)
        fast_settings = GameSettings(speed=10)
        assert slow_settings.speed_to_delay() > fast_settings.speed_to_delay()