import unittest
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from models.fruit import Fruit
from models.snake import BOARD_WIDTH, BOARD_HEIGHT

class TestFruit(unittest.TestCase):
    
    def setUp(self):
        # Temporarily set board dimensions for testing
        self.orig_width = BOARD_WIDTH
        self.orig_height = BOARD_HEIGHT
        # Set larger board for testing
        import models.snake
        models.snake.BOARD_WIDTH = 20
        models.snake.BOARD_HEIGHT = 20
        
        self.fruit = Fruit()
    
    def tearDown(self):
        # Restore original board dimensions
        import models.snake
        models.snake.BOARD_WIDTH = self.orig_width
        models.snake.BOARD_HEIGHT = self.orig_height
    
    def test_fruit_initialization(self):
        # Fruit should be within board boundaries
        x, y = self.fruit.position
        self.assertGreaterEqual(x, 0)
        self.assertLess(x, 20)  # BOARD_WIDTH
        self.assertGreaterEqual(y, 0)
        self.assertLess(y, 20)  # BOARD_HEIGHT
    
    def test_fruit_spawn(self):
        old_position = self.fruit.position
        self.fruit.spawn()
        new_position = self.fruit.position
        # Position should have changed (though there's a small chance it's the same)
        # We'll just check that it's still within bounds
        x, y = new_position
        self.assertGreaterEqual(x, 0)
        self.assertLess(x, 20)
        self.assertGreaterEqual(y, 0)
        self.assertLess(y, 20)
    
    def test_fruit_pulse(self):
        initial_offset = self.fruit.pulse_offset
        initial_direction = self.fruit.pulse_direction
        
        # Update pulse a few times
        for _ in range(25):  # Enough to change direction
            self.fruit.update_pulse()
        
        # Pulse offset should have changed
        self.assertNotEqual(self.fruit.pulse_offset, initial_offset)
        # Pulse direction might have changed
        # (it might not have if we didn't update enough times)
    
    def test_fruit_pulse_radius(self):
        radius = self.fruit.get_pulse_radius()
        self.assertGreaterEqual(radius, 1.0)
        self.assertLessEqual(radius, 2.0)

if __name__ == '__main__':
    unittest.main()
