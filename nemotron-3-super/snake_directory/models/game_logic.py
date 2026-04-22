from enum import Enum
from typing import Optional
from models.snake import Snake
from models.fruit import Fruit
from models.board import Board

class GameState(Enum):
    MENU = 1
    PLAYING = 2
    PAUSED = 3
    GAME_OVER = 4
    GAME_WON = 5

class GameLogic:
    def __init__(self, board_width: int = 18, board_height: int = 18, 
                 initial_snake_size: int = 3, snake_speed: int = 5):
        self.board = Board(board_width, board_height)
        self.snake = Snake(board_width // 2, board_height // 2, initial_snake_size)
        # Set board dimensions on snake for movement
        self.snake.board_width = board_width
        self.snake.board_height = board_height
        self.fruit = Fruit()
        self.state = GameState.MENU
        self.score = 0
        self.snake_speed = snake_speed
        self.last_move_time = 0
        self.move_delay = 1000 // snake_speed  # milliseconds between moves
    
    def update(self, dt: float) -> dict:
        """Update game state and return any events"""
        events = {
            'eat_fruit': False,
            'self_collision': False,
            'wall_collision': False,
            'game_won': False,
            'game_over': False
        }
        
        if self.state != GameState.PLAYING:
            return events
        
        # Update timer for snake movement
        self.last_move_time += dt
        
        # Move snake at fixed intervals
        if self.last_move_time >= self.move_delay:
            self.last_move_time = 0
            self.snake.move()
            
            # Check for collisions
            head_pos = self.snake.get_head_position()
            
            # Check wall collision
            if not self.board.is_inside_board(head_pos):
                events['wall_collision'] = True
                self.state = GameState.GAME_OVER
            
            # Check self collision
            elif self.snake.check_self_collision():
                events['self_collision'] = True
                self.state = GameState.GAME_OVER
            
            # Check fruit consumption
            elif head_pos == self.fruit.position:
                events['eat_fruit'] = True
                self.snake.grow()
                self.score += 1
                self.fruit.spawn()
                
                # Check if snake fills entire board (win condition)
                if len(self.snake.positions) == self.board.width * self.board.height:
                    events['game_won'] = True
                    self.state = GameState.GAME_WON
        
        return events
    
    def change_direction(self, direction):
        """Change snake direction"""
        if self.state == GameState.PLAYING:
            self.snake.change_direction(direction)
    
    def toggle_pause(self):
        """Toggle pause state"""
        if self.state == GameState.PLAYING:
            self.state = GameState.PAUSED
        elif self.state == GameState.PAUSED:
            self.state = GameState.PLAYING
    
    def reset_game(self, board_width: int, board_height: int, 
                   initial_snake_size: int, snake_speed: int):
        """Reset game with new parameters"""
        self.board = Board(board_width, board_height)
        self.snake = Snake(board_width // 2, board_height // 2, initial_snake_size)
        # Set board dimensions on snake for movement
        self.snake.board_width = board_width
        self.snake.board_height = board_height
        self.fruit = Fruit()
        self.state = GameState.PLAYING
        self.score = 0
        self.snake_speed = snake_speed
        self.last_move_time = 0
        self.move_delay = 1000 // snake_speed
    
    def is_game_over(self) -> bool:
        return self.state == GameState.GAME_OVER
    
    def is_game_won(self) -> bool:
        return self.state == GameState.GAME_WON
    
    def is_paused(self) -> bool:
        return self.state == GameState.PAUSED
    
    def is_playing(self) -> bool:
        return self.state == GameState.PLAYING
    
    def is_in_menu(self) -> bool:
        return self.state == GameState.MENU
