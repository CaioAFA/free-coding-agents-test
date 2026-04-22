import pygame
import random
import math
from dataclasses import dataclass


@dataclass
class Particle:
    x: float
    y: float
    vx: float
    vy: float
    life: int
    max_life: int
    color: tuple[int, int, int]
    size: int


@dataclass
class ScreenShake:
    intensity: int = 0
    duration: int = 0


class Effects:
    def __init__(self):
        self.particles: list[Particle] = []
        self.screen_shake = ScreenShake()
        self.flash_color: tuple[int, int, int] | None = None
        self.flash_duration: int = 0
        self.fruit_pulse: float = 0.0

    def spawn_eat_particles(
        self, x: int, y: int, cell_size: int, color: tuple[int, int, int]
    ) -> None:
        center_x = x * cell_size + cell_size // 2
        center_y = y * cell_size + cell_size // 2
        for _ in range(12):
            angle = random.uniform(0, 2 * math.pi)
            speed = random.uniform(2, 5)
            self.particles.append(Particle(
                x=center_x,
                y=center_y,
                vx=math.cos(angle) * speed,
                vy=math.sin(angle) * speed,
                life=30,
                max_life=30,
                color=color,
                size=random.randint(2, 5),
            ))


    def spawn_win_particles(self, cell_size: int) -> None:
        for _ in range(30):
            x = random.randint(0, 600)
            y = random.randint(0, 600)
            angle = random.uniform(0, 2 * math.pi)
            speed = random.uniform(1, 3)
            self.particles.append(Particle(
                x=x,
                y=y,
                vx=math.cos(angle) * speed,
                vy=math.sin(angle) * speed - 2,
                life=60,
                max_life=60,
                color=(random.randint(100, 255), random.randint(100, 255), 0),
                size=random.randint(3, 7),
            ))

    def spawn_lose_particles(self, cell_size: int) -> None:
        for _ in range(20):
            x = random.randint(100, 500)
            y = random.randint(100, 500)
            self.particles.append(Particle(
                x=x,
                y=y,
                vx=random.uniform(-3, 3),
                vy=random.uniform(-5, 0),
                life=40,
                max_life=40,
                color=(255, random.randint(0, 100), 0),
                size=random.randint(4, 8),
            ))


    def trigger_screen_shake(self, intensity: int, duration: int) -> None:
        self.screen_shake.intensity = intensity
        self.screen_shake.duration = duration

    def trigger_flash(self, color: tuple[int, int, int], duration: int) -> None:
        self.flash_color = color
        self.flash_duration = duration

    def update(self) -> None:
        if self.screen_shake.duration > 0:
            self.screen_shake.duration -= 1

        if self.flash_duration > 0:
            self.flash_duration -= 1

        try:
            self.fruit_pulse = (math.sin(pygame.time.get_ticks() * 0.01) + 1) / 2 * 0.3 + 1.0
        except:
            self.fruit_pulse = 1.0

        self.particles = [p for p in self.particles if p.life > 0]
        for p in self.particles:
            p.x += p.vx
            p.y += p.vy
            p.vy += 0.2
            p.life -= 1

    def get_shake_offset(self) -> tuple[int, int]:
        if self.screen_shake.duration > 0:
            return (
                random.randint(-self.screen_shake.intensity, self.screen_shake.intensity),
                random.randint(-self.screen_shake.intensity, self.screen_shake.intensity),
            )
        return (0, 0)

    def draw_particles(self, screen: pygame.Surface) -> None:
        for p in self.particles:
            alpha = int(255 * (p.life / p.max_life))
            size = int(p.size * (p.life / p.max_life))
            if size > 0:
                surface = pygame.Surface((size * 2, size * 2), pygame.SRCALPHA)
                color = (*p.color, alpha)
                pygame.draw.circle(surface, color, (size, size), size)
                screen.blit(surface, (int(p.x - size), int(p.y - size)))

    def draw_flash(self, screen: pygame.Surface) -> None:
        if self.flash_duration > 0:
            overlay = pygame.Surface((600, 600), pygame.SRCALPHA)
            alpha = int(100 * (self.flash_duration / 30))
            overlay.fill((*self.flash_color, alpha) if self.flash_color else (255, 255, 255, alpha))
            screen.blit(overlay, (0, 0))