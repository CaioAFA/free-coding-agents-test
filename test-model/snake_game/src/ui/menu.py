import pygame
from constants import (
    MIN_BOARD_SIZE,
    MAX_BOARD_SIZE,
    MIN_SNAKE_SPEED,
    MAX_SNAKE_SPEED,
    MIN_INITIAL_SNAKE_SIZE,
    MAX_INITIAL_SNAKE_SIZE,
    DEFAULT_BOARD_SIZE,
    DEFAULT_SNAKE_SPEED,
    DEFAULT_INITIAL_SNAKE_SIZE,
)
from ui.colors import TEXT_COLOR, MENU_HIGHLIGHT


class MenuState:
    def __init__(self):
        self.speed: int = DEFAULT_SNAKE_SPEED
        self.board_size: int = DEFAULT_BOARD_SIZE
        self.initial_size: int = DEFAULT_INITIAL_SNAKE_SIZE
        self.selected_option: int = 0
        self.options: list[str] = ["Speed", "Board Size", "Initial Size", "Start"]

    def handle_input(self, event: pygame.event.Event) -> bool:
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP:
                self.selected_option = (self.selected_option - 1) % len(self.options)
                return True
            elif event.key == pygame.K_DOWN:
                self.selected_option = (self.selected_option + 1) % len(self.options)
                return True
            elif event.key == pygame.K_LEFT:
                self._decrement_selected()
                return True
            elif event.key == pygame.K_RIGHT:
                self._increment_selected()
                return True
            elif event.key == pygame.K_RETURN or event.key == pygame.K_SPACE:
                if self.selected_option == len(self.options) - 1:
                    return True
        return False

    def _decrement_selected(self) -> None:
        if self.selected_option == 0:
            self.speed = max(MIN_SNAKE_SPEED, self.speed - 1)
        elif self.selected_option == 1:
            new_size = max(MIN_BOARD_SIZE, self.board_size - 1)
            if new_size > self.initial_size:
                self.board_size = new_size
        elif self.selected_option == 2:
            self.initial_size = max(MIN_INITIAL_SNAKE_SIZE, self.initial_size - 1)

    def _increment_selected(self) -> None:
        if self.selected_option == 0:
            self.speed = min(MAX_SNAKE_SPEED, self.speed + 1)
        elif self.selected_option == 1:
            self.board_size = min(MAX_BOARD_SIZE, self.board_size + 1)
        elif self.selected_option == 2:
            new_size = min(self.board_size - 1, self.initial_size + 1)
            if new_size >= MIN_INITIAL_SNAKE_SIZE:
                self.initial_size = new_size

    def draw(self, screen: pygame.Surface, font: pygame.font.Font, title_font: pygame.font.Font) -> None:
        screen.fill((0, 0, 0))

        title = title_font.render("SNAKE GAME", True, TEXT_COLOR)
        title_rect = title.get_rect(center=(screen.get_width() // 2, 80))
        screen.blit(title, title_rect)

        option_y_start = 180
        line_height = 60

        for i, option in enumerate(self.options):
            y = option_y_start + i * line_height

            if i == self.selected_option:
                color = MENU_HIGHLIGHT
                prefix = "> "
            else:
                color = TEXT_COLOR
                prefix = "  "

            text = font.render(f"{prefix}{option}", True, color)
            text_rect = text.get_rect(center=(screen.get_width() // 2 - 100, y))
            screen.blit(text, text_rect)

            if i < len(self.options) - 1:
                if i == 0:
                    value = str(self.speed)
                elif i == 1:
                    value = f"{self.board_size}x{self.board_size}"
                else:
                    value = str(self.initial_size)

                value_text = font.render(value, True, color)
                value_rect = value_text.get_rect(center=(screen.get_width() // 2 + 100, y))
                screen.blit(value_text, value_rect)

        instructions = font.render("Arrows to navigate, Enter/Space to select", True, (150, 150, 150))
        instructions_rect = instructions.get_rect(center=(screen.get_width() // 2, screen.get_height() - 50))
        screen.blit(instructions, instructions_rect)