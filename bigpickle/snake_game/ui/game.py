import pygame
import time
from snake_game.models.direction import Direction
from snake_game.models.game_state import GameState, GameSettings
from snake_game.models.snake import Snake
from snake_game.models.board import Board
from snake_game.models.direction_queue import DirectionQueue
from snake_game.effects.particles import ParticleSystem
from snake_game.effects.screen_shake import ScreenShake


class Game:
    WINDOW_SIZE = 600
    FPS = 60

    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((self.WINDOW_SIZE, self.WINDOW_SIZE))
        pygame.display.set_caption("Snake Game")
        self.clock = pygame.time.Clock()
        self.font = pygame.font.Font(None, 36)
        self.large_font = pygame.font.Font(None, 72)

        self.settings = GameSettings()
        self.state = GameState.MENU

        self.board: Board = None
        self.snake: Snake = None
        self.direction_queue = DirectionQueue()
        self.score = 0
        self.last_update = 0

        self.particles = ParticleSystem()
        self.screen_shake = ScreenShake()

        self.menu_selection = 0
        self.menu_values = [5, 9, 3]
        self.menu_labels = ["Speed", "Board Size", "Initial Length"]

        self.end_message_timer = 0
        self.fruit_pulse = 0

    def run(self):
        running = True
        while running:
            self.handle_events()
            self.update()
            self.render()
            self.clock.tick(self.FPS)
        pygame.quit()

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                import sys
                sys.exit()

            if event.type == pygame.KEYDOWN:
                if self.state == GameState.MENU:
                    self.handle_menu_input(event.key)
                elif self.state in (GameState.PLAYING, GameState.PAUSED):
                    self.handle_game_input(event.key)

    def handle_menu_input(self, key):
        if key == pygame.K_ESCAPE:
            import sys
            sys.exit()
        elif key == pygame.K_UP:
            self.menu_selection = (self.menu_selection - 1) % 3
        elif key == pygame.K_DOWN:
            self.menu_selection = (self.menu_selection + 1) % 3
        elif key == pygame.K_LEFT:
            if self.menu_selection == 0:
                self.menu_values[0] = max(1, self.menu_values[0] - 1)
            elif self.menu_selection == 1:
                self.menu_values[1] = max(3, self.menu_values[1] - 1)
            elif self.menu_selection == 2:
                self.menu_values[2] = max(3, self.menu_values[2] - 1)
        elif key == pygame.K_RIGHT:
            if self.menu_selection == 0:
                self.menu_values[0] = min(10, self.menu_values[0] + 1)
            elif self.menu_selection == 1:
                self.menu_values[1] = min(18, self.menu_values[1] + 1)
            elif self.menu_selection == 2:
                self.menu_values[2] = min(6, self.menu_values[2] + 1)
        elif key in (pygame.K_RETURN, pygame.K_SPACE):
            self.start_game()

    def handle_game_input(self, key):
        if key == pygame.K_ESCAPE:
            self.return_to_menu()
        elif key in (pygame.K_SPACE, pygame.K_RETURN):
            if self.state == GameState.PLAYING:
                self.state = GameState.PAUSED
            elif self.state == GameState.PAUSED:
                self.state = GameState.PLAYING
        elif key in (pygame.K_UP, pygame.K_DOWN, pygame.K_LEFT, pygame.K_RIGHT):
            direction = self.key_to_direction(key)
            if direction and not self.snake.direction.is_opposite(direction):
                self.direction_queue.push(direction)

    def key_to_direction(self, key):
        mapping = {
            pygame.K_UP: Direction.UP,
            pygame.K_DOWN: Direction.DOWN,
            pygame.K_LEFT: Direction.LEFT,
            pygame.K_RIGHT: Direction.RIGHT,
        }
        return mapping.get(key)

    def start_game(self):
        self.settings = GameSettings(
            speed=self.menu_values[0],
            board_size=self.menu_values[1],
            initial_snake_size=self.menu_values[2],
        )
        self.board = Board(self.settings.board_size)
        self.snake = Snake(self.board, self.settings.initial_snake_size)
        occupied = set(self.snake.positions)
        occupied.add(self.snake.head)
        self.board.spawn_fruit(occupied)
        self.direction_queue.clear()
        self.score = 0
        self.state = GameState.PLAYING
        self.last_update = time.time()
        self.particles.clear()
        self.screen_shake.trigger(0)

    def return_to_menu(self):
        self.state = GameState.MENU

    def update(self):
        if self.state == GameState.PLAYING:
            self.update_game()
        if self.state in (GameState.WIN, GameState.LOSE):
            self.check_end_timer()
        self.particles.update()
        self.screen_shake.update()
        self.fruit_pulse = (self.fruit_pulse + 0.1) % (2 * 3.14159)

    def check_end_timer(self):
        current_time = time.time()
        if self.state == GameState.WIN:
            self.particles.emit_confetti(
                self.WINDOW_SIZE // 2 + 150,
                self.WINDOW_SIZE,
                count=3,
                lifetime=120,
            )
        if current_time - self.end_message_timer >= 2:
            self.return_to_menu()

    def update_game(self):
        current_time = time.time()
        delay = self.settings.speed_to_delay() / 1000.0

        if current_time - self.last_update >= delay:
            self.last_update = current_time
            self.process_turn()

    def process_turn(self):
        next_direction = self.direction_queue.get_next()
        if next_direction and not next_direction.is_opposite(self.snake.direction):
            self.snake.direction = next_direction

        head_x, head_y = self.snake.head
        new_x = head_x + self.snake.direction.dx
        new_y = head_y + self.snake.direction.dy

        if new_x < 0 or new_y < 0 or new_x >= self.board.size or new_y >= self.board.size:
            self.trigger_lose()
            return

        will_grow = self.snake.growth_pending > 0

        if will_grow:
            if (new_x, new_y) in self.snake.positions:
                self.trigger_lose()
                return
        else:
            if (new_x, new_y) in self.snake.body[:-1]:
                self.trigger_lose()
                return

        self.snake.move()

        if self.snake.collides_with_fruit():
            new_len = len(self.snake.positions)
            total_cells = self.board.size * self.board.size
            if new_len == total_cells:
                self.trigger_win()
                return

            self.score += 1
            self.snake.grows_by_one()
            occupied = set(self.snake.positions)
            self.board.spawn_fruit(occupied)
            self.trigger_eat_effect()

        if self.snake.fill_board():
            self.trigger_win()
            return

    def trigger_eat_effect(self):
        cell_size = self.WINDOW_SIZE // self.board.size
        fx, fy = self.board.fruit_position
        x = fx * cell_size + cell_size // 2
        y = fy * cell_size + cell_size // 2
        self.particles.emit_burst(x, y, (255, 0, 0), 30, 40)
        self.screen_shake.trigger(5)

    def trigger_lose(self):
        self.state = GameState.LOSE
        self.end_message_timer = time.time()
        cell_size = self.WINDOW_SIZE // self.board.size
        hx, hy = self.snake.head
        x = hx * cell_size + cell_size // 2
        y = hy * cell_size + cell_size // 2
        self.particles.emit_burst(x, y, (0, 255, 0), 50, 60)
        self.screen_shake.trigger(10)

    def trigger_win(self):
        self.state = GameState.WIN
        self.end_message_timer = time.time()
        for _ in range(5):
            self.particles.emit_confetti(
                self.WINDOW_SIZE // 2,
                0,
                count=10,
                lifetime=180,
            )

    def render(self):
        self.screen.fill((0, 0, 0))

        offset_x = self.screen_shake.offset_x
        offset_y = self.screen_shake.offset_y

        if self.state == GameState.MENU:
            self.render_menu()
        else:
            self.render_game(offset_x, offset_y)

        self.render_particles(offset_x, offset_y)
        pygame.display.flip()

    def render_menu(self):
        title = self.large_font.render("SNAKE", True, (0, 255, 0))
        title_rect = title.get_rect(center=(self.WINDOW_SIZE // 2, 100))
        self.screen.blit(title, title_rect)

        for i, (label, value) in enumerate(zip(self.menu_labels, self.menu_values)):
            color = (255, 255, 0) if i == self.menu_selection else (255, 255, 255)
            text = self.font.render(f"{label}: {value}", True, color)
            rect = text.get_rect(center=(self.WINDOW_SIZE // 2, 250 + i * 50))
            self.screen.blit(text, rect)

        if self.menu_selection == 0:
            hint = self.font.render("< 1-10 >", True, (150, 150, 150))
        elif self.menu_selection == 1:
            hint = self.font.render("< 3-18 >", True, (150, 150, 150))
        else:
            hint = self.font.render("< 3-6 >", True, (150, 150, 150))
        hint_rect = hint.get_rect(center=(self.WINDOW_SIZE // 2, 400))
        self.screen.blit(hint, hint_rect)

        start_text = self.font.render("Press SPACE or ENTER to start", True, (100, 100, 100))
        start_rect = start_text.get_rect(center=(self.WINDOW_SIZE // 2, 500))
        self.screen.blit(start_text, start_rect)

    def render_game(self, offset_x: int, offset_y: int):
        cell_size = self.WINDOW_SIZE // self.board.size
        board_rect = pygame.Rect(
            offset_x,
            offset_y,
            cell_size * self.board.size,
            cell_size * self.board.size,
        )
        pygame.draw.rect(self.screen, (20, 20, 20), board_rect)
        pygame.draw.rect(self.screen, (50, 50, 50), board_rect, 2)

        if self.snake:
            self.render_snake(cell_size, offset_x, offset_y)
            self.render_fruit(cell_size, offset_x, offset_y)
            self.render_score()

        if self.state == GameState.PAUSED:
            paused = self.font.render("PAUSED", True, (255, 255, 0))
            rect = paused.get_rect(center=(self.WINDOW_SIZE // 2, self.WINDOW_SIZE // 2))
            self.screen.blit(paused, rect)

        if self.state == GameState.WIN:
            self.render_end_message("YOU WIN!", (0, 255, 0))
        elif self.state == GameState.LOSE:
            self.render_end_message("YOU LOSE!", (255, 0, 0))

    def render_snake(self, cell_size: int, offset_x: int, offset_y: int):
        for i, pos in enumerate(self.snake.positions):
            x, y = pos
            distance_from_head = i
            brightness = max(50, 255 - distance_from_head * 20)
            color = (0, brightness, 0)

            rect = pygame.Rect(
                offset_x + x * cell_size + 1,
                offset_y + y * cell_size + 1,
                cell_size - 2,
                cell_size - 2,
            )
            pygame.draw.rect(self.screen, color, rect)

    def render_fruit(self, cell_size: int, offset_x: int, offset_y: int):
        fx, fy = self.board.fruit_position
        pulse_scale = 1 + 0.2 * self.fruit_pulse
        radius = int((cell_size // 2 - 2) * pulse_scale)

        center_x = offset_x + fx * cell_size + cell_size // 2
        center_y = offset_y + fy * cell_size + cell_size // 2

        pygame.draw.circle(self.screen, (255, 0, 0), (center_x, center_y), radius)

    def render_score(self):
        score_text = self.font.render(f"Score: {self.score}", True, (255, 255, 255))
        self.screen.blit(score_text, (10, 10))

    def render_end_message(self, text: str, color: tuple):
        alpha = abs(int(255 * (1 if self.end_message_timer == 0 else
            (2 - (time.time() - self.end_message_timer)) / 2)))

        transparent_color = (*color, alpha)

        message = self.large_font.render(text, True, color)
        rect = message.get_rect(center=(self.WINDOW_SIZE // 2, self.WINDOW_SIZE // 2))
        self.screen.blit(message, rect)

    def render_particles(self, offset_x: int, offset_y: int):
        for particle in self.particles.particles:
            pygame.draw.circle(
                self.screen,
                particle.color,
                (int(particle.x) + offset_x, int(particle.y) + offset_y),
                3,
            )