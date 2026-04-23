import pytest
from snake_directory.models.game_state import GameState, GamePhase


class TestGameState:
    def test_initial_phase_is_menu(self):
        state = GameState()
        assert state.phase == GamePhase.MENU

    def test_set_phase(self):
        state = GameState()
        state.set_phase(GamePhase.PLAYING)
        assert state.phase == GamePhase.PLAYING

    def test_set_phase_to_paused(self):
        state = GameState()
        state.set_phase(GamePhase.PLAYING)
        state.set_phase(GamePhase.PAUSED)
        assert state.phase == GamePhase.PAUSED

    def test_set_phase_to_win(self):
        state = GameState()
        state.set_phase(GamePhase.WIN)
        assert state.phase == GamePhase.WIN

    def test_set_phase_to_lose(self):
        state = GameState()
        state.set_phase(GamePhase.LOSE)
        assert state.phase == GamePhase.LOSE

    def test_default_parameters(self):
        state = GameState()
        assert state.speed == 5
        assert state.board_size == 10
        assert state.initial_snake_size == 3
        assert state.score == 0

    def test_set_parameters(self):
        state = GameState()
        state.set_parameters(speed=8, board_size=15, initial_snake_size=4)
        assert state.speed == 8
        assert state.board_size == 15
        assert state.initial_snake_size == 4

    def test_reset_for_new_game(self):
        state = GameState()
        state.set_phase(GamePhase.PLAYING)
        state.score = 10
        state.reset_for_new_game()
        assert state.phase == GamePhase.PLAYING
        assert state.score == 0

    def test_transition_to_menu_resets(self):
        state = GameState()
        state.set_phase(GamePhase.WIN)
        state.score = 100
        state.transition_to_menu()
        assert state.phase == GamePhase.MENU

    def test_game_over_timer_initially_none(self):
        state = GameState()
        assert state.game_over_timer is None

    def test_set_game_over_timer(self):
        state = GameState()
        state.set_game_over_timer(2000)
        assert state.game_over_timer == 2000

    def test_decrease_game_over_timer(self):
        state = GameState()
        state.set_game_over_timer(2000)
        state.decrease_game_over_timer(100)
        assert state.game_over_timer == 1900

    def test_is_game_over_timer_done(self):
        state = GameState()
        state.set_game_over_timer(0)
        assert state.is_game_over_timer_done() is True

    def test_is_game_over_timer_not_done(self):
        state = GameState()
        state.set_game_over_timer(1000)
        assert state.is_game_over_timer_done() is False