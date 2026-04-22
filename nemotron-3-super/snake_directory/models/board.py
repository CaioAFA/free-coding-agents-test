from typing import Tuple
from .snake import BOARD_WIDTH, BOARD_HEIGHT

class Board:
    def __init__(self, width: int = BOARD_WIDTH, height: int = BOARD_HEIGHT):
        self.width = width
        self.height = height
        self.cell_size = 600 // max(width, height)  # 600x600 window
        self.offset_x = (600 - width * self.cell_size) // 2
        self.offset_y = (600 - height * self.cell_size) // 2
    
    def get_cell_position(self, grid_pos: Tuple[int, int]) -> Tuple[int, int]:
        """Convert grid coordinates to pixel coordinates"""
        x, y = grid_pos
        pixel_x = self.offset_x + x * self.cell_size
        pixel_y = self.offset_y + y * self.cell_size
        return (pixel_x, pixel_y)
    
    def is_inside_board(self, position: Tuple[int, int]) -> bool:
        """Check if position is inside board boundaries"""
        x, y = position
        return 0 <= x < self.width and 0 <= y < self.height
