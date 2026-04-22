import pygame
from collections import deque
from models.snake import Direction

class DirectionQueue:
    def __init__(self):
        self.queue = deque()
        self.last_direction = Direction.RIGHT
    
    def add_direction(self, direction: Direction):
        # Prevent 180-degree turns
        if (direction.value[0] * -1, direction.value[1] * -1) != self.last_direction.value:
            # Only add if it's different from the last queued direction
            if not self.queue or self.queue[-1] != direction:
                self.queue.append(direction)
    
    def get_next_direction(self) -> Direction:
        if self.queue:
            direction = self.queue.popleft()
            self.last_direction = direction
            return direction
        return self.last_direction
    
    def is_empty(self) -> bool:
        return len(self.queue) == 0
    
    def reset(self):
        self.queue.clear()
        self.last_direction = Direction.RIGHT

class InputHandler:
    def __init__(self):
        self.direction_queue = DirectionQueue()
        self.paused = False
        self.quit_requested = False
        self.return_to_menu = False
    
    def handle_events(self) -> dict:
        """Handle all pygame events and return actions"""
        actions = {
            'quit': False,
            'return_to_menu': False,
            'pause': False,
            'direction_change': None,
            'enter_pressed': False,
            'space_pressed': False
        }
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                actions['quit'] = True
                self.quit_requested = True
            
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    actions['return_to_menu'] = True
                    self.return_to_menu = True
                
                elif event.key == pygame.K_UP:
                    self.direction_queue.add_direction(Direction.UP)
                
                elif event.key == pygame.K_DOWN:
                    self.direction_queue.add_direction(Direction.DOWN)
                
                elif event.key == pygame.K_LEFT:
                    self.direction_queue.add_direction(Direction.LEFT)
                
                elif event.key == pygame.K_RIGHT:
                    self.direction_queue.add_direction(Direction.RIGHT)
                
                elif event.key == pygame.K_RETURN:
                    actions['enter_pressed'] = True
                
                elif event.key == pygame.K_SPACE:
                    actions['space_pressed'] = True
                    actions['pause'] = True
                    self.paused = not self.paused
        
        # Check if we should change direction based on queue
        if not self.direction_queue.is_empty():
            actions['direction_change'] = self.direction_queue.get_next_direction()
        
        return actions
    
    def is_paused(self) -> bool:
        return self.paused
    
    def should_quit(self) -> bool:
        return self.quit_requested
    
    def should_return_to_menu(self) -> bool:
        return self.return_to_menu
    
    def reset(self):
        self.direction_queue.reset()
        self.paused = False
        self.quit_requested = False
        self.return_to_menu = False
