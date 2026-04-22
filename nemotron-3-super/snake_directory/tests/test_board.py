import unittest
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from models.board import Board

class TestBoard(unittest.TestCase):
    
    def setUp(self):
        self.board = Board(20, 20)  # 20x20 board for testing
    
    def test_board_initialization(self):
        self.assertEqual(self.board.width, 20)
        self.assertEqual(self.board.height, 20)
        # Cell size should be 600 // max(20, 20) = 30
        self.assertEqual(self.board.cell_size, 30)
        # Offset should center the board
        self.assertEqual(self.board.offset_x, (600 - 20 * 30) // 2)
        self.assertEqual(self.board.offset_y, (600 - 20 * 30) // 2)
    
    def test_get_cell_position(self):
        # Test position (0, 0) should be at offset
        pos = self.board.get_cell_position((0, 0))
        self.assertEqual(pos, (self.board.offset_x, self.board.offset_y))
        
        # Test position (1, 0) should be one cell to the right
        pos = self.board.get_cell_position((1, 0))
        self.assertEqual(pos, (self.board.offset_x + self.board.cell_size, self.board.offset_y))
        
        # Test position (0, 1) should be one cell down
        pos = self.board.get_cell_position((0, 1))
        self.assertEqual(pos, (self.board.offset_x, self.board.offset_y + self.board.cell_size))
    
    def test_is_inside_board(self):
        # Test positions inside board
        self.assertTrue(self.board.is_inside_board((0, 0)))
        self.assertTrue(self.board.is_inside_board((19, 19)))
        self.assertTrue(self.board.is_inside_board((10, 10)))
        
        # Test positions outside board
        self.assertFalse(self.board.is_inside_board((-1, 0)))
        self.assertFalse(self.board.is_inside_board((20, 0)))
        self.assertFalse(self.board.is_inside_board((0, -1)))
        self.assertFalse(self.board.is_inside_board((0, 20)))
        self.assertFalse(self.board.is_inside_board((-5, -5)))
        self.assertFalse(self.board.is_inside_board((25, 25)))

if __name__ == '__main__':
    unittest.main()
