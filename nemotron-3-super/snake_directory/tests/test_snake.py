import unittest
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from models.snake import Snake, Direction

class TestSnake(unittest.TestCase):
    
    def setUp(self):
        # Temporarily set board dimensions for testing
        from models.snake import BOARD_WIDTH, BOARD_HEIGHT
        self.orig_width = BOARD_WIDTH
        self.orig_height = BOARD_HEIGHT
        # Set larger board for testing to avoid boundary issues
        import models.snake
        models.snake.BOARD_WIDTH = 20
        models.snake.BOARD_HEIGHT = 20
        
        self.snake = Snake(10, 10, 3)
    
    def tearDown(self):
        # Restore original board dimensions
        import models.snake
        models.snake.BOARD_WIDTH = self.orig_width
        models.snake.BOARD_HEIGHT = self.orig_height
    
    def test_snake_initialization(self):
        self.assertEqual(len(self.snake.positions), 3)
        self.assertEqual(self.snake.get_head_position(), (10, 10))
        self.assertEqual(self.snake.direction, Direction.RIGHT)
    
    def test_snake_move(self):
        initial_head = self.snake.get_head_position()
        self.snake.move()
        new_head = self.snake.get_head_position()
        # Should have moved right (direction.RIGHT)
        self.assertEqual(new_head, ((initial_head[0] + 1) % 20, initial_head[1]))
    
    def test_snake_change_direction(self):
        # Test changing to up direction
        self.snake.change_direction(Direction.UP)
        self.assertEqual(self.snake.direction, Direction.UP)
        
        # Test preventing 180-degree turn (can't go down when going up)
        self.snake.change_direction(Direction.DOWN)
        self.assertEqual(self.snake.direction, Direction.UP)  # Should remain up
        
        # Test changing to left is allowed
        self.snake.change_direction(Direction.LEFT)
        self.assertEqual(self.snake.direction, Direction.LEFT)
    
    def test_snake_grow(self):
        initial_length = len(self.snake.positions)
        self.snake.grow()
        self.snake.move()  # Move to actually grow
        self.assertEqual(len(self.snake.positions), initial_length + 1)
    
    def test_snake_self_collision(self):
        # Create a snake that will collide with itself
        snake = Snake(10, 10, 3)
        # Force positions to create a collision scenario
        snake.positions = [(10, 10), (9, 10), (9, 9), (10, 9)]  # Forms a loop
        # Move head to collide with body
        snake.positions.insert(0, (9, 10))  # Head moves to position already in body
        snake.positions.pop()  # Remove tail to keep same length
        self.assertTrue(snake.check_self_collision())
    
    def test_snake_gradient_color(self):
        # Test head color (should be brightest)
        head_color = self.snake.get_gradient_color(0)
        self.assertEqual(head_color[0], 0)  # Red channel
        self.assertEqual(head_color[2], 0)  # Blue channel
        self.assertGreater(head_color[1], 200)  # Green channel should be high
        
        # Test tail color (should be darker)
        tail_color = self.snake.get_gradient_color(len(self.snake.positions) - 1)
        self.assertEqual(tail_color[0], 0)  # Red channel
        self.assertEqual(tail_color[2], 0)  # Blue channel
        self.assertLess(tail_color[1], head_color[1])  # Green should be less than head

if __name__ == '__main__':
    unittest.main()
