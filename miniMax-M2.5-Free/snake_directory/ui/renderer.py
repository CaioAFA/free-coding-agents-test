import pygame
from snake_directory.models.board import Position


class Renderer:
    def __init__(self, width: int = 600, height: int = 600):
        pygame.init()
        self.screen = pygame.display.set_mode((width, height))
        pygame.display.set_caption("Snake Game")
        self.width = width
        self.height = height
        self.background_color = (20, 20, 30)
        self.grid_color = (40, 40, 50)
        self.clock = pygame.time.Clock()
        self.screen_shake_offset = Position(0, 0)

    def clear(self):
        self.screen.fill(self.background_color)

    def flip(self):
        pygame.display.flip()

    def tick(self, fps: int = 60):
        return self.clock.tick(fps)

    def get_cell_size(self, board_size: int) -> int:
        return self.width // board_size

    def get_screen_offset(self, cell_size: int, board_size: int) -> Position:
        total_size = cell_size * board_size
        offset_x = (self.width - total_size) // 2
        offset_y = (self.height - total_size) // 2
        return Position(offset_x, offset_y)

    def world_to_screen(self, pos: Position, cell_size: int, offset: Position) -> tuple:
        screen_x = offset.x + pos.x * cell_size + self.screen_shake_offset.x
        screen_y = offset.y + pos.y * cell_size + self.screen_shake_offset.y
        return (screen_x, screen_y)

    def draw_rect(self, pos: Position, cell_size: int, offset: Position, color: tuple):
        screen_pos = self.world_to_screen(pos, cell_size, offset)
        pygame.draw.rect(self.screen, color, (*screen_pos, cell_size - 1, cell_size - 1))

    def draw_circle(self, pos: Position, cell_size: int, offset: Position, color: tuple, radius: float = 0.4):
        screen_pos = self.world_to_screen(pos, cell_size, offset)
        center = (screen_pos[0] + cell_size // 2, screen_pos[1] + cell_size // 2)
        pygame.draw.circle(self.screen, color, center, int(cell_size * radius))

    def draw_text(self, text: str, x: int, y: int, color: tuple, size: int = 32, center: bool = False):
        font = pygame.font.Font(None, size)
        surface = font.render(text, True, color)
        if center:
            rect = surface.get_rect(center=(x, y))
            self.screen.blit(surface, rect)
        else:
            self.screen.blit(surface, (x, y))

    def draw_grid(self, cell_size: int, board_size: int):
        offset = self.get_screen_offset(cell_size, board_size)
        for i in range(board_size + 1):
            x = offset.x + i * cell_size
            y_start = offset.y
            y_end = offset.y + board_size * cell_size
            pygame.draw.line(self.screen, self.grid_color, (x, y_start), (x, y_end), 1)

            y = offset.y + i * cell_size
            x_start = offset.x
            x_end = offset.x + board_size * cell_size
            pygame.draw.line(self.screen, self.grid_color, (x_start, y), (x_end, y), 1)

    def set_screen_shake(self, offset: Position):
        self.screen_shake_offset = offset

    def update_screen_shake(self, intensity: int):
        import random
        self.screen_shake_offset = Position(
            random.randint(-intensity, intensity),
            random.randint(-intensity, intensity)
        )

    def decay_screen_shake(self, decay: float = 0.8):
        self.screen_shake_offset = Position(
            int(self.screen_shake_offset.x * decay),
            int(self.screen_shake_offset.y * decay)
        )

    def quit(self):
        pygame.quit()