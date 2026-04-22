import random
import pygame
from typing import Tuple

class Fruit:
    def __init__(self):
        self.position: Tuple[int, int] = (0, 0)
        self.pulse_offset = 0
        self.pulse_direction = 1
        self.spawn()
    
    def spawn(self):
        """Spawn fruit at a random position"""
        # Import here to avoid circular imports
        from .snake import BOARD_WIDTH, BOARD_HEIGHT
        self.position = (
            random.randint(0, BOARD_WIDTH - 1),
            random.randint(0, BOARD_HEIGHT - 1)
        )
    
    def update_pulse(self):
        """Update fruit pulsing animation"""
        self.pulse_offset += 0.1 * self.pulse_direction
        if self.pulse_offset >= 2.0 or self.pulse_offset <= 0:
            self.pulse_direction *= -1
    
    def get_pulse_radius(self) -> float:
        """Get radius for pulsing effect (1.0 to 2.0)"""
        return 1.0 + self.pulse_offset
