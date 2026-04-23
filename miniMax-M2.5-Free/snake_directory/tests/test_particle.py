import pytest
from snake_directory.models.particle import Particle, ParticleSystem
from snake_directory.models.board import Position


class TestParticle:
    def test_particle_initialization(self):
        particle = Particle(Position(5, 5), Position(1, 0), 255, (255, 0, 0), 60)
        assert particle.position == Position(5, 5)
        assert particle.velocity == Position(1, 0)
        assert particle.life == 255
        assert particle.color == (255, 0, 0)
        assert particle.max_life == 60

    def test_particle_update(self):
        particle = Particle(Position(5, 5), Position(1, 1), 255, (255, 0, 0), 60)
        particle.update()
        assert particle.position == Position(6, 6)
        assert particle.life < 255


class TestParticleSystem:
    def test_empty_system(self):
        system = ParticleSystem()
        assert len(system.particles) == 0

    def test_add_particle(self):
        system = ParticleSystem()
        system.add_particle(Position(5, 5), Position(1, 0), 255, (255, 0, 0), 60)
        assert len(system.particles) == 1

    def test_update_particles(self):
        system = ParticleSystem()
        system.add_particle(Position(5, 5), Position(1, 0), 255, (255, 0, 0), 60)
        system.update()
        assert len(system.particles) <= 1

    def test_clear(self):
        system = ParticleSystem()
        system.add_particle(Position(5, 5), Position(1, 0), 255, (255, 0, 0), 60)
        system.clear()
        assert len(system.particles) == 0

    def test_burst_creates_particles(self):
        system = ParticleSystem()
        system.burst(Position(5, 5), 10, (255, 0, 0))
        assert len(system.particles) == 10

    def test_explosion_creates_particles(self):
        system = ParticleSystem()
        system.explosion(Position(5, 5), 20, (0, 255, 0))
        assert len(system.particles) == 20

    def test_confetti_creates_particles(self):
        system = ParticleSystem()
        system.confetti(Position(5, 5), 30)
        assert len(system.particles) == 30

    def test_get_alive_particles(self):
        system = ParticleSystem()
        system.add_particle(Position(5, 5), Position(1, 0), 255, (255, 0, 0), 60)
        system.add_particle(Position(3, 3), Position(0, 0), 0, (255, 0, 0), 60)
        alive = system.get_alive_particles()
        assert len(alive) == 1