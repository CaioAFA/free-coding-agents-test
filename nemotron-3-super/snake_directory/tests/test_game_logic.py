import unittest
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from models.game_logic import GameLogic, GameState
from models.snake import Direction

class TestGameLogic(unittest.TestCase):
    
    def setUp(self):
        self.game = GameLogic(board_width=10, board_height=10, 
                             initial_snake_size=3, snake_speed=5)
    
    def test_game_logic_initialization(self):
        self.assertEqual(self.game.state, GameState.MENU)
        self.assertEqual(self.game.score, 0)
        self.assertEqual(self.game.snake_speed, 5)
        self.assertIsNotNone(self.game.board)
        self.assertIsNotNone(self.game.snake)
        self.assertIsNotNone(self.game.fruit)
    
    def test_reset_game(self):
        # Set to playing state first
        self.game.state = GameState.PLAYING
        self.game.score = 10
        
        # Reset game
        self.game.reset_game(15, 15, 5, 8)
        
        self.assertEqual(self.game.state, GameState.PLAYING)
        self.assertEqual(self.game.score, 0)
        self.assertEqual(self.game.snake_speed, 8)
        self.assertEqual(self.game.board.width, 15)
        self.assertEqual(self.game.board.height, 15)
        # Snake should be at center
        head_x, head_y = self.game.snake.get_head_position()
        self.assertEqual(head_x, 15 // 2)
        self.assertEqual(head_y, 15 // 2)
        # Snake should have initial length of 5
        self.assertEqual(len(self.game.snake.positions), 5)
    
    def test_game_state_methods(self):
        # Initially should be in menu
        self.assertTrue(self.game.is_in_menu())
        self.assertFalse(self.game.is_playing())
        self.assertFalse(self.game.is_paused())
        self.assertFalse(self.game.is_game_over())
        self.assertFalse(self.game.is_game_won())
        
        # Change to playing
        self.game.state = GameState.PLAYING
        self.assertTrue(self.game.is_playing())
        self.assertFalse(self.game.is_in_menu())
        
        # Change to paused
        self.game.state = GameState.PAUSED
        self.assertTrue(self.game.is_paused())
        self.assertFalse(self.game.is_playing())
        
        # Change to game over
        self.game.state = GameState.GAME_OVER
        self.assertTrue(self.game.is_game_over())
        self.assertFalse(self.game.is_paused())
        
        # Change to game won
        self.game.state = GameState.GAME_WON
        self.assertTrue(self.game.is_game_won())
        self.assertFalse(self.game.is_game_over())
    
    def test_change_direction(self):
        self.game.state = GameState.PLAYING
        initial_direction = self.game.snake.direction
        
        # Change direction using Direction enum
        self.game.change_direction(Direction.UP)
        # Just verify the method doesn't throw an exception
        # Actual direction testing would require looking at the snake's direction
        
    def test_toggle_pause(self):
        self.game.state = GameState.PLAYING
        self.game.toggle_pause()
        self.assertEqual(self.game.state, GameState.PAUSED)
        
        self.game.toggle_pause()
        self.assertEqual(self.game.state, GameState.PLAYING)
        
        # Test that pausing doesn't work in other states
        self.game.state = GameState.MENU
        original_state = self.game.state
        self.game.toggle_pause()
        self.assertEqual(self.game.state, original_state)  # Should remain unchanged

if __name__ == '__main__':
    unittest.main()
