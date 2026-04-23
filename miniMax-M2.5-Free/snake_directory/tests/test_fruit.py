import pytest
from snake_directory.models.fruit import Fruit
from snake_directory.models.board import Position


class TestFruit:
    def test_initial_position(self):
        fruit = Fruit(Position(5, 5))
        assert fruit.position == Position(5, 5)

    def test_is_active_initially(self):
        fruit = Fruit(Position(5, 5))
        assert fruit.is_active is True

    def test_deactivate(self):
        fruit = Fruit(Position(5, 5))
        fruit.deactivate()
        assert fruit.is_active is False

    def test_activate(self):
        fruit = Fruit(Position(5, 5))
        fruit.deactivate()
        fruit.activate()
        assert fruit.is_active is True

    def test_pulse_offset_starts_at_zero(self):
        fruit = Fruit(Position(5, 5))
        assert fruit.pulse_offset == 0

    def test_update_pulse(self):
        fruit = Fruit(Position(5, 5))
        initial = fruit.pulse_offset
        fruit.update_pulse(16)
        assert fruit.pulse_offset == (initial + 16) % 360