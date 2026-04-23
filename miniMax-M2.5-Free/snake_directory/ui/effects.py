import math
from snake_directory.models.board import Position
from snake_directory.models.snake import Snake
from snake_directory.models.fruit import Fruit
from snake_directory.models.particle import ParticleSystem


class Effects:
    @staticmethod
    def get_snake_color(body_index: int, total_body_length: int) -> tuple:
        max_fade = 155
        fade_amount = int((body_index / max(total_body_length - 1, 1)) * max_fade)
        green_value = 255 - fade_amount
        return (0, green_value, 0)

    @staticmethod
    def get_fruit_pulse_size(pulse_offset: int, base_size: float = 0.4) -> float:
        pulse = math.sin(math.radians(pulse_offset))
        return base_size + pulse * 0.1

    @staticmethod
    def get_pulsing_alpha(pulse_offset: int, min_alpha: int = 128, max_alpha: int = 255) -> int:
        pulse = (math.sin(math.radians(pulse_offset)) + 1) / 2
        return int(min_alpha + pulse * (max_alpha - min_alpha))

    @staticmethod
    def draw_snake_gradient(screen, snake: Snake, cell_size: int, offset: Position):
        head = snake.get_head()
        body = snake.get_body_without_head()
        
        Effects._draw_snake_segment(screen, head, cell_size, offset, (0, 255, 0))
        
        for i, segment in enumerate(body):
            color = Effects.get_snake_color(i + 1, len(body) + 1)
            Effects._draw_snake_segment(screen, segment, cell_size, offset, color)

    @staticmethod
    def _draw_snake_segment(screen, pos: Position, cell_size: int, offset: Position, color: tuple):
        import pygame
        screen_pos = (offset.x + pos.x * cell_size, offset.y + pos.y * cell_size)
        pygame.draw.rect(screen, color, (*screen_pos, cell_size - 1, cell_size - 1))

    @staticmethod
    def draw_fruit_pulsing(screen, fruit: Fruit, cell_size: int, offset: Position):
        import pygame
        pulse_size = Effects.get_fruit_pulse_size(fruit.pulse_offset)
        
        screen_pos = (offset.x + fruit.position.x * cell_size, offset.y + fruit.position.y * cell_size)
        center = (screen_pos[0] + cell_size // 2, screen_pos[1] + cell_size // 2)
        
        pygame.draw.circle(screen, (255, 50, 50), center, int(cell_size * pulse_size))

    @staticmethod
    def draw_particles(screen, particle_system: ParticleSystem, cell_size: int, offset: Position):
        import pygame
        for particle in particle_system.get_alive_particles():
            life_ratio = particle.life / particle.max_life
            color_rgb = particle.color[:3]
            
            screen_x = offset.x + int(particle.position.x * cell_size + cell_size // 2)
            screen_y = offset.y + int(particle.position.y * cell_size + cell_size // 2)
            
            radius = max(2, int(cell_size // 4 * life_ratio))
            pygame.draw.circle(screen, color_rgb, (screen_x, screen_y), radius)

    @staticmethod
    def draw_pulsing_text(screen, text: str, x: int, y: int, color: tuple, pulse_offset: int, size: int = 64):
        import pygame
        alpha = Effects.get_pulsing_alpha(pulse_offset)
        
        font = pygame.font.Font(None, size)
        surface = font.render(text, True, color)
        surface.set_alpha(alpha)
        rect = surface.get_rect(center=(x, y))
        screen.blit(surface, rect)

    @staticmethod
    def draw_confetti(screen, particle_system: ParticleSystem, cell_size: int, offset: Position):
        import pygame
        for particle in particle_system.get_alive_particles():
            color = particle.color
            if not isinstance(color, tuple) or len(color) < 3:
                continue
            
            screen_x = offset.x + int(particle.position.x * cell_size)
            screen_y = offset.y + int(particle.position.y * cell_size)
            
            pygame.draw.rect(screen, color[:3], (screen_x, screen_y, 4, 8))