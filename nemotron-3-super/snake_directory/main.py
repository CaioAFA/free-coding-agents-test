import pygame
import sys
from ui.menu import Menu, ParameterMenu
from ui.input_handler import InputHandler
from models.game_logic import GameLogic, GameState
from ui.renderer import Renderer, ParticleSystem

def main():
    # Initialize pygame
    pygame.init()
    
    # Set up display
    screen = pygame.display.set_mode((600, 600))
    pygame.display.set_caption("Snake Game!")
    clock = pygame.time.Clock()
    
    # Set up fonts
    font = pygame.font.Font(None, 36)
    title_font = pygame.font.Font(None, 72)
    small_font = pygame.font.Font(None, 24)
    
    # Initialize game components
    input_handler = InputHandler()
    game_logic = GameLogic()
    renderer = Renderer(screen, game_logic.board)
    particle_system = ParticleSystem()
    
    # Game state variables
    pulse_effect = 0.0  # For pulsing animations
    
    # Menu callbacks
    def start_game(speed, board_size, initial_size):
        game_logic.reset_game(board_size, board_size, initial_size, speed)
    
    def quit_game():
        input_handler.quit_requested = True
    
    # Create main menu
    from ui.menu import MenuItem
    def start_param_menu():
        nonlocal show_parameter_menu
        show_parameter_menu = True
    
    main_menu_items = [
        MenuItem("Start Game", start_param_menu),
        MenuItem("Quit Game", quit_game)
    ]
    main_menu = Menu("SNAKE GAME!", main_menu_items)
    
    # Create parameter menu
    from ui.menu import ParameterMenu
    param_menu_items = [
        ("Snake Speed", 1, 10, 5, lambda s: None),  # Will be used in start_game
        ("Board Size", 3, 18, 18, lambda s: None),  # Will be used in start_game
        ("Initial Size", 3, 6, 3, lambda s: None)   # Will be used in start_game
    ]
    # We'll need to store the values temporarily
    temp_params = {'speed': 5, 'size': 18, 'initial': 3}
    
    def update_speed(value):
        temp_params['speed'] = value
    
    def update_size(value):
        temp_params['size'] = value
    
    def update_initial(value):
        temp_params['initial'] = value
    
    param_menu_items[0] = ("Snake Speed", 1, 10, 5, update_speed)
    param_menu_items[1] = ("Board Size", 3, 18, 18, update_size)
    param_menu_items[2] = ("Initial Size", 3, 6, 3, update_initial)
    
    def start_game_with_params():
        start_game(temp_params['speed'], temp_params['size'], temp_params['initial'])
    
    # Create the parameter menu
    param_menu = ParameterMenu("SET PARAMETERS", param_menu_items)
    
    # Replace the last item's action to start the game
    param_menu.items[-1].action = start_game_with_params
    
    # Main game loop
    running = True
    frame_count = 0
    show_parameter_menu = False  # Track which menu to show
    print("Starting main game loop")
    while running:
        dt = clock.tick(60) / 1000.0  # Delta time in seconds
        pulse_effect += dt
        frame_count += 1
        
        # Handle events
        actions = input_handler.handle_events()
        
        # Handle menu-specific actions
        if game_logic.is_in_menu():
            if show_parameter_menu:
                # Handle parameter menu actions
                param_action = param_menu.handle_event(pygame.event.Event(pygame.KEYDOWN, {'key': pygame.K_RETURN}) if actions.get('direction_change') is not None else pygame.event.Event(pygame.NOEVENT))
                # Actually, let's check what the parameter menu returns for Enter key
                # We'll handle this by checking if Enter was pressed and getting the action from the menu
                if actions.get('direction_change') is None:  # This is a hack - we need to check for Enter key properly
                    # Let's rework this to properly check for Enter key
                    pass
                # For now, let's use a simpler approach - check if Enter was pressed via our actions dict
                # We need to modify input_handler to return Enter key press
            else:
                # Handle main menu actions
                if actions['return_to_menu'] and actions['direction_change'] is None:
                    # Enter was pressed on main menu (no direction change means it was Enter, not navigation)
                    if main_menu.selected_index == 0:  # "Start Game" selected
                        show_parameter_menu = True
                        print("Switching to parameter menu")
                    elif main_menu.selected_index == 1:  # "Quit Game" selected
                        actions['quit'] = True
        else:
            # Reset menu flag when leaving menu
            show_parameter_menu = False
    
    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
