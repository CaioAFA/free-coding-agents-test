import pygame
from typing import List, Tuple, Callable, Optional

class MenuItem:
    def __init__(self, text: str, action: Callable, selected: bool = False):
        self.text = text
        self.action = action
        self.selected = selected
        self.rect = None
    
    def draw(self, screen: pygame.Surface, font: pygame.font.Font, x: int, y: int):
        color = (255, 255, 0) if self.selected else (255, 255, 255)
        text_surface = font.render(self.text, True, color)
        self.rect = text_surface.get_rect(topleft=(x, y))
        screen.blit(text_surface, self.rect)

class Menu:
    def __init__(self, title: str, items: List["MenuItem"]):
        self.title = title
        self.items = items
        self.selected_index = 0
        self._update_selection()
    
    def _update_selection(self):
        for i, item in enumerate(self.items):
            item.selected = (i == self.selected_index)
    
    def handle_event(self, event: pygame.event.Event) -> Optional[Callable]:
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP:
                self.selected_index = (self.selected_index - 1) % len(self.items)
                self._update_selection()
                return None
            elif event.key == pygame.K_DOWN:
                self.selected_index = (self.selected_index + 1) % len(self.items)
                self._update_selection()
                return None
            elif event.key == pygame.K_RETURN or event.key == pygame.K_SPACE:
                return self.items[self.selected_index].action
        return None
    
    def draw(self, screen: pygame.Surface, font: pygame.font.Font, title_font: pygame.font.Font):
        # Draw title
        title_surface = title_font.render(self.title, True, (0, 255, 0))
        title_rect = title_surface.get_rect(centerx=screen.get_width()//2, y=100)
        screen.blit(title_surface, title_rect)
        
        # Draw menu items
        for i, item in enumerate(self.items):
            item.draw(screen, font, 
                     screen.get_width()//2 - 100, 
                     200 + i * 50)

class ParameterMenu(Menu):
    def __init__(self, title: str, parameters: List[Tuple[str, int, int, int, Callable]]):
        """
        parameters: list of (name, min_value, max_value, initial_value, callback)
        """
        items = []
        self.parameters = {}
        for name, min_val, max_val, initial_val, callback in parameters:
            self.parameters[name] = {
                'value': initial_val,
                'min': min_val,
                'max': max_val,
                'callback': callback
            }
            # Create display text
            text = f"{name}: {initial_val}"
            action = lambda n=name: None  # Placeholder
            items.append(MenuItem(text, action))
        
        super().__init__(title, items)
    
    def handle_event(self, event: pygame.event.Event) -> Optional[Callable]:
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP:
                self.selected_index = (self.selected_index - 1) % len(self.items)
                self._update_selection()
                return None
            elif event.key == pygame.K_DOWN:
                self.selected_index = (self.selected_index + 1) % len(self.items)
                self._update_selection()
                return None
            elif event.key == pygame.K_LEFT:
                # Decrease selected parameter
                param_name = list(self.parameters.keys())[self.selected_index]
                param = self.parameters[param_name]
                if param['value'] > param['min']:
                    param['value'] -= 1
                    # Update display text
                    self.items[self.selected_index].text = f"{param_name}: {param['value']}"
                    param['callback'](param['value'])
                return None
            elif event.key == pygame.K_RIGHT:
                # Increase selected parameter
                param_name = list(self.parameters.keys())[self.selected_index]
                param = self.parameters[param_name]
                if param['value'] < param['max']:
                    param['value'] += 1
                    # Update display text
                    self.items[self.selected_index].text = f"{param_name}: {param['value']}"
                    param['callback'](param['value'])
                return None
            elif event.key == pygame.K_RETURN or event.key == pygame.K_SPACE:
                return self.items[self.selected_index].action
        return None
