import pygame
import random
from snake_directory.models.board import Board, Position
from snake_directory.models.snake import Snake, Direction
from snake_directory.models.fruit import Fruit
from snake_directory.models.particle import ParticleSystem
from snake_directory.models.game_state import GameState, GamePhase
from snake_directory.ui.renderer import Renderer
from snake_directory.ui.menu import MenuController
from snake_directory.ui.effects import Effects


class Game:
    def __init__(self):
        self.game_state = GameState()
        self.renderer = Renderer()
        self.menu = MenuController(self.game_state)
        
        self.board = None
        self.snake = None
        self.fruit = None
        self.particle_system = ParticleSystem()
        
        self.screen_shake_intensity = 0
        self.pulse_offset = 0
        self.move_timer = 0
        self.move_interval = 100
        
        self.running = True

    def start_new_game(self):
        board_size = self.game_state.board_size
        self.board = Board(board_size)
        
        center = board_size // 2
        initial_size = self.game_state.initial_snake_size
        
        self.snake = Snake(
            Position(center, center),
            initial_size,
            Direction.RIGHT
        )
        
        self._spawn_fruit()
        
        self.game_state.score = 0
        self.move_interval = self._calculate_move_interval()
        self.move_timer = 0
        self.particle_system.clear()

    def _calculate_move_interval(self) -> int:
        speed = self.game_state.speed
        return max(50, 200 - (speed - 1) * 15)

    def _spawn_fruit(self):
        if self.snake is None:
            return
        
        occupied = set(self.snake.body)
        all_positions = self.board.all_positions()
        available = [pos for pos in all_positions if pos not in occupied]
        
        if available:
            self.fruit = Fruit(random.choice(available))
        else:
            self.fruit = None

    def handle_input(self, key):
        if self.game_state.phase == GamePhase.MENU:
            result = self.menu.handle_key(key)
            if result == "START":
                self.start_new_game()
        
        elif self.game_state.phase == GamePhase.PLAYING:
            if key == "ESCAPE":
                self.game_state.set_phase(GamePhase.MENU)
            elif key in ("SPACE", "ENTER"):
                self.game_state.set_phase(GamePhase.PAUSED)
            elif key == "UP":
                self.snake.set_direction(Direction.UP)
            elif key == "DOWN":
                self.snake.set_direction(Direction.DOWN)
            elif key == "LEFT":
                self.snake.set_direction(Direction.LEFT)
            elif key == "RIGHT":
                self.snake.set_direction(Direction.RIGHT)
        
        elif self.game_state.phase == GamePhase.PAUSED:
            if key in ("SPACE", "ENTER", "ESCAPE"):
                if key == "ESCAPE":
                    self.game_state.set_phase(GamePhase.MENU)
                else:
                    self.game_state.set_phase(GamePhase.PLAYING)
        
        elif self.game_state.phase in (GamePhase.WIN, GamePhase.LOSE):
            if key == "ESCAPE":
                self.game_state.set_phase(GamePhase.MENU)

    def update(self, delta_ms: int):
        self.pulse_offset = (self.pulse_offset + delta_ms) % 360
        
        if self.fruit:
            self.fruit.update_pulse(delta_ms)
        
        self.particle_system.update()
        
        if self.screen_shake_intensity > 0:
            self.renderer.update_screen_shake(self.screen_shake_intensity)
            self.screen_shake_intensity = int(self.screen_shake_intensity * 0.8)
            if self.screen_shake_intensity < 1:
                self.screen_shake_intensity = 0
                self.renderer.set_screen_shake(Position(0, 0))
        
        if self.game_state.phase == GamePhase.PLAYING:
            self._update_playing(delta_ms)
        
        elif self.game_state.phase in (GamePhase.WIN, GamePhase.LOSE):
            self._update_game_over(delta_ms)

    def _update_playing(self, delta_ms: int):
        self.move_timer += delta_ms
        
        if self.move_timer >= self.move_interval:
            self.move_timer = 0
            
            self.snake.process_direction_queue()
            self.snake.move()
            
            head = self.snake.get_head()
            
            if not self.board.is_valid_position(head):
                self._trigger_lose()
                return
            
            if self.snake.check_self_collision():
                self._trigger_lose()
                return
            
            if self.fruit and head == self.fruit.position:
                self.snake.grow()
                self.game_state.score += 1
                
                self.particle_system.burst(Position(head.x, head.y), 15, (255, 50, 50))
                self.screen_shake_intensity = 10
                
                self._spawn_fruit()
                
                if self.board.is_win_condition_met(self.snake.body):
                    self._trigger_win()
                    return
            
            if self.fruit is None and self.board.is_win_condition_met(self.snake.body):
                self._trigger_win()

    def _trigger_win(self):
        self.game_state.set_phase(GamePhase.WIN)
        self.game_state.set_game_over_timer(2000)
        self.particle_system.confetti(Position(self.game_state.board_size // 2, 0), 50)

    def _trigger_lose(self):
        self.game_state.set_phase(GamePhase.LOSE)
        self.game_state.set_game_over_timer(2000)
        
        head = self.snake.get_head()
        self.particle_system.explosion(head, 30, (0, 255, 0))
        self.screen_shake_intensity = 15

    def _update_game_over(self, delta_ms: int):
        self.game_state.decrease_game_over_timer(delta_ms)
        
        if self.game_state.is_game_over_timer_done():
            self.game_state.set_phase(GamePhase.MENU)

    def render(self):
        self.renderer.clear()
        
        if self.game_state.phase == GamePhase.MENU:
            self._render_menu()
        elif self.game_state.phase in (GamePhase.PLAYING, GamePhase.PAUSED, GamePhase.WIN, GamePhase.LOSE):
            self._render_game()
        
        self.renderer.flip()

    def _render_menu(self):
        cell_size = self.renderer.get_cell_size(10)
        offset = self.renderer.get_screen_offset(cell_size, 10)
        
        self.renderer.draw_text("SNAKE", 300, 150, (0, 255, 0), 72, center=True)
        
        options = self.menu.get_options()
        selected = self.menu.get_selected_option()
        
        for i, option in enumerate(options):
            color = (255, 255, 255) if i != selected else (0, 255, 0)
            y = 250 + i * 50
            
            if option == "START GAME":
                self.renderer.draw_text(option, 300, y, color, 36, center=True)
            elif option == "SPEED":
                self.renderer.draw_text(f"SPEED: {self.menu.get_speed_display()}", 300, y, color, 36, center=True)
            elif option == "BOARD SIZE":
                self.renderer.draw_text(f"BOARD: {self.menu.get_board_size_display()}", 300, y, color, 36, center=True)
            elif option == "INIT SNAKE SIZE":
                self.renderer.draw_text(f"SNAKE: {self.menu.get_snake_size_display()}", 300, y, color, 36, center=True)
        
        self.renderer.draw_text("Press ENTER to start", 300, 550, (100, 100, 100), 24, center=True)

    def _render_game(self):
        cell_size = self.renderer.get_cell_size(self.game_state.board_size)
        offset = self.renderer.get_screen_offset(cell_size, self.game_state.board_size)
        
        self.renderer.draw_grid(cell_size, self.game_state.board_size)
        
        if self.fruit:
            Effects.draw_fruit_pulsing(self.renderer.screen, self.fruit, cell_size, offset)
        
        Effects.draw_snake_gradient(self.renderer.screen, self.snake, cell_size, offset)
        
        Effects.draw_particles(self.renderer.screen, self.particle_system, cell_size, offset)
        
        self.renderer.draw_text(f"Score: {self.game_state.score}", 10, 10, (255, 255, 255), 24)
        
        if self.game_state.phase == GamePhase.PAUSED:
            Effects.draw_pulsing_text(self.renderer.screen, "PAUSED", 300, 300, (255, 255, 255), self.pulse_offset, 48)
        
        elif self.game_state.phase == GamePhase.WIN:
            Effects.draw_particles(self.renderer.screen, self.particle_system, cell_size, offset)
            Effects.draw_confetti(self.renderer.screen, self.particle_system, cell_size, offset)
            Effects.draw_pulsing_text(self.renderer.screen, "YOU WIN!", 300, 300, (0, 255, 0), self.pulse_offset, 64)
        
        elif self.game_state.phase == GamePhase.LOSE:
            Effects.draw_pulsing_text(self.renderer.screen, "YOU LOSE!", 300, 300, (255, 0, 0), self.pulse_offset, 64)

    def run(self):
        while self.running:
            delta_ms = self.renderer.tick(60)
            
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                elif event.type == pygame.KEYDOWN:
                    key = self._get_key_name(event.key)
                    self.handle_input(key)
            
            self.update(delta_ms)
            self.render()
        
        self.renderer.quit()

    def _get_key_name(self, key):
        key_map = {
            pygame.K_UP: "UP",
            pygame.K_DOWN: "DOWN",
            pygame.K_RIGHT: "RIGHT",
            pygame.K_LEFT: "LEFT",
            pygame.K_ESCAPE: "ESCAPE",
            pygame.K_SPACE: "SPACE",
            pygame.K_RETURN: "ENTER",
        }
        return key_map.get(key, None)


if __name__ == "__main__":
    game = Game()
    game.run()