import pygame
import math
import random
from typing import List, Tuple
from models.snake import Snake, Direction
from models.fruit import Fruit
from models.board import Board

class Renderer:
    def __init__(self, screen: pygame.Surface, board: Board):
        self.screen = screen
        self.board = board
        # Colors
        self.BLACK = (0, 0, 0)
        self.WHITE = (255, 255, 255)
        self.GREEN = (0, 255, 0)
        self.RED = (255, 0, 0)
        self.GOLD = (255, 215, 0)
        
        # Screen shake variables
        self.screen_shake = 0
        self.shake_intensity = 0
    
    def draw_snake(self, snake: Snake):
        for i, position in enumerate(snake.positions):
            color = snake.get_gradient_color(i)
            pixel_pos = self.board.get_cell_position(position)
            rect = pygame.Rect(pixel_pos[0], pixel_pos[1], 
                             self.board.cell_size, self.board.cell_size)
            pygame.draw.rect(self.screen, color, rect)
            # Draw a slightly smaller inner rectangle for better visual
            inner_rect = pygame.Rect(pixel_pos[0] + 2, pixel_pos[1] + 2,
                                   self.board.cell_size - 4, self.board.cell_size - 4)
            pygame.draw.rect(self.screen, (0, min(255, color[1] + 30), 0), inner_rect)
    
    def draw_fruit(self, fruit: Fruit, pulse_radius: float):
        pixel_pos = self.board.get_cell_position(fruit.position)
        center_x = pixel_pos[0] + self.board.cell_size // 2
        center_y = pixel_pos[1] + self.board.cell_size // 2
        radius = int((self.board.cell_size // 2) * pulse_radius)
        # Draw fruit with pulsing effect
        pygame.draw.circle(self.screen, self.RED, (center_x, center_y), radius)
        # Draw a smaller inner circle for depth
        inner_radius = max(1, radius - 2)
        pygame.draw.circle(self.screen, (255, 100, 100), (center_x, center_y), inner_radius)
    
    def draw_board(self):
        # Draw board background (optional, for now just clear screen)
        pass
    
    def draw_score(self, score: int, font: pygame.font.Font):
        score_text = font.render(f"Score: {score}", True, self.WHITE)
        self.screen.blit(score_text, (10, 10))
    
    def draw_game_over(self, message: str, color: Tuple[int, int, int], 
                       font: pygame.font.Font, pulse: float):
        # Pulsing effect for game over message
        pulse_scale = 1.0 + 0.2 * math.sin(pulse * 10)
        pulse_alpha = abs(math.sin(pulse * 5))  # For blinking
        
        # Create a surface for the text
        text_surface = font.render(message, True, color)
        # Scale the surface
        scaled_width = int(text_surface.get_width() * pulse_scale)
        scaled_height = int(text_surface.get_height() * pulse_scale)
        scaled_surface = pygame.transform.scale(text_surface, (scaled_width, scaled_height))
        
        # Apply alpha for blinking effect
        scaled_surface.set_alpha(int(255 * pulse_alpha))
        
        # Center the text
        x = (self.screen.get_width() - scaled_surface.get_width()) // 2
        y = (self.screen.get_height() - scaled_surface.get_height()) // 2
        self.screen.blit(scaled_surface, (x, y))
    
    def draw_particles(self, particles: List[dict]):
        for particle in particles:
            if particle['life'] > 0:
                # Calculate alpha based on life
                alpha = int(255 * (particle['life'] / particle['max_life']))
                color = (*particle['color'], alpha)
                # Create a surface for the particle
                size = int(particle['size'])
                particle_surface = pygame.Surface((size, size), pygame.SRCALPHA)
                pygame.draw.circle(particle_surface, color, 
                                 (size // 2, size // 2), size // 2)
                self.screen.blit(particle_surface, 
                               (particle['x'] - size // 2, particle['y'] - size // 2))
    
    def apply_screen_shake(self):
        if self.screen_shake > 0:
            offset_x = random.randint(-self.shake_intensity, self.shake_intensity)
            offset_y = random.randint(-self.shake_intensity, self.shake_intensity)
            # Create a temporary surface to apply the shake
            temp_surface = self.screen.copy()
            self.screen.fill(self.BLACK)
            self.screen.blit(temp_surface, (offset_x, offset_y))
            self.screen_shake -= 1

class Particle:
    def __init__(self, x: float, y: float, color: Tuple[int, int, int], 
                 size: int, life: float, velocity: Tuple[float, float]):
        self.x = x
        self.y = y
        self.color = color
        self.size = size
        self.life = life
        self.max_life = life
        self.velocity = velocity
    
    def update(self, dt: float):
        self.x += self.velocity[0] * dt
        self.y += self.velocity[1] * dt
        self.life -= dt
        return self.life > 0
    
    def to_dict(self):
        return {
            'x': self.x,
            'y': self.y,
            'color': self.color,
            'size': self.size,
            'life': self.life,
            'max_life': self.max_life
        }

class ParticleSystem:
    def __init__(self):
        self.particles: List[Particle] = []
    
    def add_particle(self, x: float, y: float, color: Tuple[int, int, int], 
                    size: int, life: float, velocity: Tuple[float, float]):
        self.particles.append(Particle(x, y, color, size, life, velocity))
    
    def add_burst(self, x: float, y: float, color: Tuple[int, int, int], 
                 count: int, size: int, life: float, speed: float):
        """Add a burst of particles in random directions"""
        for _ in range(count):
            angle = random.uniform(0, 2 * math.pi)
            vel_x = math.cos(angle) * speed
            vel_y = math.sin(angle) * speed
            self.add_particle(x, y, color, size, life, (vel_x, vel_y))
    
    def add_confetti(self, x: float, y: float, color: Tuple[int, int, int], 
                    count: int, size: int, life: float):
        """Add confetti particles that fall down with some drift"""
        for _ in range(count):
            # Start with some upward velocity and random drift
            vel_x = random.uniform(-2, 2)
            vel_y = random.uniform(-5, -1)
            self.add_particle(x, y, color, size, life, (vel_x, vel_y))
    
    def update(self, dt: float):
        self.particles = [p for p in self.particles if p.update(dt)]
    
    def get_particles(self) -> List[dict]:
        return [p.to_dict() for p in self.particles]
    
    def clear(self):
        self.particles.clear()
