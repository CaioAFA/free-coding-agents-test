import pygame
import time
from enum import Enum

from constants import (
    WINDOW_WIDTH,
    WINDOW_HEIGHT,
    FPS,
    get_tick_delay,
    get_cell_size,
)
from models.snake import Snake, Direction
from models.fruit import Fruit
from models.board import Board
from ui.menu import MenuState
from ui.renderer import Renderer
from ui.colors import TEXT_COLOR, FRUIT as FRUIT_COLOR
from ui.effects import Effects


class GameState(Enum):
    MENU = "menu"
    PLAYING = "playing"
    PAUSED = "paused"
    GAME_OVER = "game_over"
    WIN = "win"


class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        pygame.display.set_caption("Snake Game")
        self.clock = pygame.time.Clock()
        self.running = True
        self.state = GameState.MENU
        self.menu = MenuState()
        self.font = pygame.font.Font(None, 36)
        self.title_font = pygame.font.Font(None, 48)
        self.score_font = pygame.font.Font(None, 28)
        self.effects = Effects()

    def start_game(self, speed: int, board_size: int, initial_size: int) -> None:
        self.board = Board(size=board_size)
        self.snake = Snake()
        self.snake.set_initial_position(board_size, initial_size)
        self.fruit = Fruit()
        self.speed = speed
        self.score = initial_size
        self.renderer = Renderer(self.screen, self.board)
        self.effects = Effects()
        self._spawn_fruit()
        self.state = GameState.PLAYING
        self.last_move_time = time.time()
        self.game_over_timer = 0

    def _spawn_fruit(self) -> None:
        occupied = set(self.snake.body)
        self.fruit.random_position(self.board.size, occupied)

    def handle_input(self) -> None:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
                return

            if event.type == pygame.KEYDOWN:
                if self.state == GameState.MENU:
                    if event.key == pygame.K_ESCAPE:
                        self.running = False
                        return
                    if event.key == pygame.K_RETURN or event.key == pygame.K_SPACE:
                        if self.menu.selected_option == len(self.menu.options) - 1:
                            self.start_game(
                                self.menu.speed,
                                self.menu.board_size,
                                self.menu.initial_size,
                            )
                    else:
                        self.menu.handle_input(event)

                elif self.state == GameState.PLAYING:
                    if event.key == pygame.K_ESCAPE:
                        self.state = GameState.MENU
                    elif event.key in (pygame.K_SPACE, pygame.K_RETURN):
                        self.state = GameState.PAUSED
                    elif event.key == pygame.K_UP:
                        self.snake.enqueue_direction(Direction.UP)
                    elif event.key == pygame.K_DOWN:
                        self.snake.enqueue_direction(Direction.DOWN)
                    elif event.key == pygame.K_LEFT:
                        self.snake.enqueue_direction(Direction.LEFT)
                    elif event.key == pygame.K_RIGHT:
                        self.snake.enqueue_direction(Direction.RIGHT)

                elif self.state == GameState.PAUSED:
                    if event.key == pygame.K_ESCAPE:
                        self.state = GameState.MENU
                    if event.key in (pygame.K_SPACE, pygame.K_RETURN):
                        self.state = GameState.PLAYING
                        self.last_move_time = time.time()

                elif self.state in (GameState.GAME_OVER, GameState.WIN):
                    if event.key == pygame.K_ESCAPE:
                        self.state = GameState.MENU
                    if event.key in (pygame.K_RETURN, pygame.K_SPACE):
                        self.state = GameState.MENU

    def update(self) -> None:
        self.effects.update()

        if self.state == GameState.PLAYING:
            current_time = time.time()
            tick_delay = get_tick_delay(self.speed) / 1000.0

            if current_time - self.last_move_time >= tick_delay:
                self.last_move_time = current_time
                self._move_snake()

    def _move_snake(self) -> None:
        self.snake.move()

        if self.snake.collides_with_self():
            self.effects.trigger_screen_shake(10, 15)
            self.effects.spawn_lose_particles(get_cell_size(self.board.size))
            self.state = GameState.GAME_OVER
            return

        if self.snake.collides_with_board(self.board.size):
            self.effects.trigger_screen_shake(10, 15)
            self.effects.spawn_lose_particles(get_cell_size(self.board.size))
            self.state = GameState.GAME_OVER
            return

        if self.snake.head == self.fruit.position():
            self.effects.spawn_eat_particles(
                self.fruit.x, self.fruit.y, get_cell_size(self.board.size), FRUIT_COLOR
            )
            self.effects.trigger_screen_shake(3, 5)
            self.snake.grow()
            self.score = self.snake.length
            if self.score >= self.board.total_cells:
                self.effects.spawn_win_particles(get_cell_size(self.board.size))
                self.state = GameState.WIN
                return
            self._spawn_fruit()

    def draw(self) -> None:
        self.screen.fill((0, 0, 0))

        if self.state == GameState.MENU:
            self.menu.draw(self.screen, self.font, self.title_font)
        elif self.state in (
            GameState.PLAYING,
            GameState.PAUSED,
            GameState.GAME_OVER,
            GameState.WIN,
        ):
            self.renderer.draw_background()
            self.renderer.draw_grid()
            self.renderer.draw_fruit(self.fruit, self.effects.fruit_pulse)
            self.renderer.draw_snake(self.snake)
            self.renderer.draw_score(self.score_font, self.score)

            self.effects.draw_particles(self.screen)
            self.effects.draw_flash(self.screen)

            if self.state == GameState.PAUSED:
                self.renderer.draw_paused(self.font)
            elif self.state == GameState.GAME_OVER:
                self.renderer.draw_lose(self.font)
            elif self.state == GameState.WIN:
                self.renderer.draw_win(self.font)

        pygame.display.flip()

    def run(self) -> None:
        self.game_over_timer = 0
        while self.running:
            self.handle_input()
            self.update()
            self.draw()
            self.clock.tick(FPS)

            if self.state in (GameState.GAME_OVER, GameState.WIN):
                self.game_over_timer += 1
                if self.game_over_timer >= 120:
                    self.state = GameState.MENU

        pygame.quit()