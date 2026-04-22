import pygame
import math
from constants import WINDOW_WIDTH, WINDOW_HEIGHT, get_cell_size
from models.snake import Snake
from models.fruit import Fruit
from models.board import Board
from ui.colors import BACKGROUND, GRID_LINES, SNAKE_HEAD, SNAKE_BODY, FRUIT, TEXT_COLOR


class Renderer:
    def __init__(self, screen: pygame.Surface, board: Board):
        self.screen = screen
        self.board = board

    def draw_background(self) -> None:
        self.screen.fill(BACKGROUND)

    def draw_grid(self) -> None:
        cell_size = get_cell_size(self.board.size)
        for i in range(self.board.size + 1):
            pygame.draw.line(
                self.screen,
                GRID_LINES,
                (i * cell_size, 0),
                (i * cell_size, WINDOW_HEIGHT),
                1,
            )
            pygame.draw.line(
                self.screen,
                GRID_LINES,
                (0, i * cell_size),
                (WINDOW_WIDTH, i * cell_size),
                1,
            )

    def draw_snake(self, snake: Snake) -> None:
        cell_size = get_cell_size(self.board.size)
        for i, (x, y) in enumerate(snake.body):
            distance = i
            green = max(255 - distance * 30, 50)
            color = (0, green, 0)
            rect = pygame.Rect(x * cell_size, y * cell_size, cell_size, cell_size)
            pygame.draw.rect(self.screen, color, rect)

    def draw_fruit(self, fruit: Fruit, pulse: float = 1.0) -> None:
        cell_size = get_cell_size(self.board.size)
        center_x = fruit.x * cell_size + cell_size // 2
        center_y = fruit.y * cell_size + cell_size // 2
        radius = int((cell_size // 2 - 2) * pulse)
        pygame.draw.circle(self.screen, FRUIT, (center_x, center_y), radius)

    def draw_score(self, font: pygame.font.Font, score: int) -> None:
        text = font.render(f"Score: {score}", True, TEXT_COLOR)
        self.screen.blit(text, (10, 10))

    def draw_paused(self, font: pygame.font.Font) -> None:
        overlay = pygame.Surface((WINDOW_WIDTH, WINDOW_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 180))
        self.screen.blit(overlay, (0, 0))

        text = font.render("PAUSED", True, TEXT_COLOR)
        text_rect = text.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2))
        self.screen.blit(text, text_rect)

    def draw_game_over(self, font: pygame.font.Font, message: str, color: tuple[int, int, int]) -> None:
        overlay = pygame.Surface((WINDOW_WIDTH, WINDOW_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 200))
        self.screen.blit(overlay, (0, 0))

        pulse = int(127 + 127 * math.sin(pygame.time.get_ticks() * 0.005))
        pulsing_color = (min(color[0] * pulse // 255, 255), min(color[1] * pulse // 255, 255), min(color[2] * pulse // 255, 255))

        text = font.render(message, True, pulsing_color)
        text_rect = text.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2))
        self.screen.blit(text, text_rect)

    def draw_win(self, font: pygame.font.Font) -> None:
        self.draw_game_over(font, "YOU WIN!", (0, 255, 0))

    def draw_lose(self, font: pygame.font.Font) -> None:
        self.draw_game_over(font, "YOU LOSE!", (255, 0, 0))