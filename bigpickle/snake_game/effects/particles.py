import random
import math
from typing import List, Tuple


class Particle:
    def __init__(self, x: float, y: float, vx: float, vy: float, color: Tuple[int, int, int], lifetime: int):
        self.x = x
        self.y = y
        self.vx = vx
        self.vy = vy
        self.color = color
        self.lifetime = lifetime
        self.max_lifetime = lifetime

    def update(self):
        self.x += self.vx
        self.y += self.vy
        self.vy += 0.1
        self.lifetime -= 1

    @property
    def is_alive(self) -> bool:
        return self.lifetime > 0

    @property
    def alpha(self) -> int:
        return int(255 * (self.lifetime / self.max_lifetime))


class ParticleSystem:
    def __init__(self):
        self.particles: List[Particle] = []

    def emit(self, x: float, y: float, color: Tuple[int, int, int], count: int = 20, lifetime: int = 60):
        for _ in range(count):
            angle = random.uniform(0, 2 * 3.14159)
            speed = random.uniform(2, 5)
            vx = math.cos(angle) * speed
            vy = math.sin(angle) * speed
            particle = Particle(x, y, vx, vy, color, lifetime)
            self.particles.append(particle)

    def emit_burst(self, x: float, y: float, color: Tuple[int, int, int], count: int = 30, lifetime: int = 60):
        self.emit(x, y, color, count, lifetime)

    def emit_confetti(self, x: float, y: float, count: int = 1, lifetime: int = 180):
        colors = [
            (255, 215, 0),
            (255, 69, 0),
            (0, 255, 127),
            (30, 144, 255),
            (255, 105, 180),
        ]
        for _ in range(count):
            color = random.choice(colors)
            vx = random.uniform(-1, 1)
            vy = random.uniform(2, 5)
            particle = Particle(x, y, vx, vy, color, lifetime)
            self.particles.append(particle)

    def update(self):
        for particle in self.particles:
            particle.update()
        self.particles = [p for p in self.particles if p.is_alive]

    def clear(self):
        self.particles.clear()