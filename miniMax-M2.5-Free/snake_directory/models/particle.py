import random
from snake_directory.models.board import Position


class Particle:
    def __init__(self, position: Position, velocity: Position, life: int, color: tuple, max_life: int):
        self.position = position
        self.velocity = velocity
        self.life = life
        self.color = color
        self.max_life = max_life

    def update(self):
        self.position = Position(
            self.position.x + self.velocity.x,
            self.position.y + self.velocity.y
        )
        self.life = max(0, self.life - 4)


class ParticleSystem:
    def __init__(self):
        self.particles: list[Particle] = []

    def add_particle(self, position: Position, velocity: Position, life: int, color: tuple, max_life: int):
        particle = Particle(position, velocity, life, color, max_life)
        self.particles.append(particle)

    def update(self):
        for particle in self.particles:
            particle.update()
        self.particles = [p for p in self.particles if p.life > 0]

    def clear(self):
        self.particles = []

    def burst(self, center: Position, count: int, color: tuple):
        for _ in range(count):
            angle = random.uniform(0, 360)
            speed = random.uniform(2, 5)
            velocity = Position(
                int(speed * (2 ** 0.5) * (angle % 90) / 45 - speed),
                int(speed * (2 ** 0.5) * (angle % 90) / 45 - speed)
            )
            if angle < 90:
                velocity = Position(int(speed), int(speed * (angle / 90)))
            elif angle < 180:
                velocity = Position(int(speed * (180 - angle) / 90), int(-speed))
            elif angle < 270:
                velocity = Position(int(-speed), int(-speed * (angle - 180) / 90))
            else:
                velocity = Position(int(-speed * (360 - angle) / 90), int(speed))

            self.add_particle(
                center,
                velocity,
                255,
                color,
                60
            )

    def explosion(self, center: Position, count: int, color: tuple):
        for _ in range(count):
            angle = random.uniform(0, 360)
            speed = random.uniform(1, 4)
            velocity = Position(
                int(speed * (2 ** 0.5) * (angle % 90) / 45 - speed),
                int(speed * (2 ** 0.5) * (angle % 90) / 45 - speed)
            )
            if angle < 90:
                velocity = Position(int(speed), int(speed * (angle / 90)))
            elif angle < 180:
                velocity = Position(int(speed * (180 - angle) / 90), int(-speed))
            elif angle < 270:
                velocity = Position(int(-speed), int(-speed * (angle - 180) / 90))
            else:
                velocity = Position(int(-speed * (360 - angle) / 90), int(speed))

            self.add_particle(
                center,
                velocity,
                255,
                color,
                60
            )

    def confetti(self, center: Position, count: int):
        colors = [
            (255, 215, 0),
            (255, 255, 0),
            (255, 165, 0),
            (255, 105, 180),
            (0, 255, 255),
            (147, 112, 219),
        ]
        for _ in range(count):
            angle = random.uniform(-60, 60)
            speed = random.uniform(1, 3)
            velocity = Position(
                int(speed * (angle / 60)),
                int(-speed)
            )
            color = random.choice(colors)
            self.add_particle(
                center,
                velocity,
                255,
                color,
                120
            )

    def get_alive_particles(self) -> list[Particle]:
        return [p for p in self.particles if p.life > 0]