import pytest
from snake_game.src.models.fruit import Fruit


class TestFruit:
    def test_default_position(self):
        fruit = Fruit()
        assert fruit.x == 0
        assert fruit.y == 0

    def test_position(self):
        fruit = Fruit()
        fruit.x = 5
        fruit.y = 7
        assert fruit.position() == (5, 7)

    def test_random_position_not_occupied(self, monkeypatch):
        monkeypatch.setattr("random.choice", lambda x: x[0])
        fruit = Fruit()
        fruit.random_position(10, {(0, 0), (1, 1)})
        assert fruit.position() not in {(0, 0), (1, 1)}

    def test_random_position_all_cells_free(self, monkeypatch):
        monkeypatch.setattr("random.choice", lambda x: x[0])
        fruit = Fruit()
        fruit.random_position(3, set())
        assert 0 <= fruit.x < 3
        assert 0 <= fruit.y < 3

    def test_random_position_no_available_cells(self):
        fruit = Fruit()
        occupied = {
            (x, y) for x in range(2) for y in range(2)
        }
        fruit.random_position(2, occupied)
        assert fruit.x == 0