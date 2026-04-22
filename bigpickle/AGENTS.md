# Snake Game!

## Description
A Python3 + Pygame implementation of the classic snake game with menus, effects, and scoring.

## Rules

### Gameplay
- Main menu to edit parameters:
  - Snake speed (1-10)
  - Board size (3x3 to 18x18)
  - Initial snake size (3-6, less than board size)
- Snake grows +1 after eating fruit
- Lose on self-collision or hitting board edge
- Win when snake fills entire board
- Arrow keys to move (180° reversal blocked)
- Space/Enter to pause/unpause
- ESC in game returns to menu (not quit)
- After losing: "YOU LOSE!" pulsing RED message, 2s delay, return to menu
- After winning: "YOU WIN!" pulsing GREEN message, 2s delay, return to menu

### Technical
- 600x600 window, non-resizable
- 60 FPS
- Direction queue: buffers multiple quick key presses for smooth turns

## Features (Implemented)

### Input Handling
- Direction queue stores multiple pending turns - allows quick successive key presses
- ESC returns to menu (quits only from main menu)

### Visual Effects
- **Snake gradient**: Head is bright green (255), body fades to darker green based on distance from head
- **Eat fruit**: Red particle burst + screen shake + fruit pulsing animation
- **Lose game**: Green explosion particles + screen shake + RED pulsing "YOU LOSE!"
- **Win game**: Golden confetti rain + GREEN pulsing "YOU WIN!"
- Fruit pulses/bounces continuously

## Running
```bash
python run.py
```

## Tests
```bash
pytest snake_game/tests/ -v
```

## Development Rules
- Unit tests for all models (pytest) using TDD
- Clean architecture: separated models/ui
- DRY and Single Responsibility principles
- Follow PEP8 principles (specially rules about line skipping and identation)
- Create requirements.txt
- Put the game code inside `snake_directory` directory
