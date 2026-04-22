import pygame
from typing import List, Tuple
from enum import Enum

class Direction(Enum):
    UP = (0, -1)
    DOWN = (0, 1)
    LEFT = (-1, 0)
    RIGHT = (1, 0)

class Snake:
    def __init__(self, x: int, y: int, initial_length: int = 3):
        self.positions: List[Tuple[int, int]] = [(x, y)]
        self.direction = Direction.RIGHT
        self.grow_pending = 0
        
        # Initialize snake body
        for i in range(1, initial_length):
            self.positions.append((x - i, y))
    
    def get_head_position(self) -> Tuple[int, int]:
        return self.positions[0]
    
    def change_direction(self, new_direction: Direction):
        # Prevent 180-degree turns
        if (new_direction.value[0] * -1, new_direction.value[1] * -1) != self.direction.value:
            self.direction = new_direction
    
    def move(self):
        head_x, head_y = self.get_head_position()
        dir_x, dir_y = self.direction.value
        # These will be set by the game logic
        board_width = getattr(self, 'board_width', 18)
        board_height = getattr(self, 'board_height', 18)
        new_head = ((head_x + dir_x) % board_width, (head_y + dir_y) % board_height)
        
        # Insert new head
        self.positions.insert(0, new_head)
        
        # Remove tail if not growing
        if self.grow_pending > 0:
            self.grow_pending -= 1
        else:
            self.positions.pop()
    
    def grow(self):
        self.grow_pending += 1
    
    def check_self_collision(self) -> bool:
        return self.get_head_position() in self.positions[1:]
    
    def get_gradient_color(self, index: int) -> Tuple[int, int, int]:
        # Head is bright green (255), body fades to darker green
        # Based on distance from head (index 0)
        max_intensity = 255
        min_intensity = 100
        if len(self.positions) <= 1:
            return (0, max_intensity, 0)
        
        # Calculate intensity based on position in snake
        ratio = index / (len(self.positions) - 1)
        intensity = int(max_intensity - (max_intensity - min_intensity) * ratio)
        return (0, intensity, 0)

# Default board dimensions
BOARD_WIDTH = 18
BOARD_HEIGHT = 18
