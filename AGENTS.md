# Snake Game!
This is a document that will describe how this Snake Game should be developed.

## Description
This is a simple Python3 + Pygame implementation of the snake game.

## Rules
- There should be a main menu, where you can edit game parameters:
    - Snake speed (from 1 to 10)
    - Board size (minimum is 9x9, maximum is 18x18)
    - Snake initial size (should be smaller than the board)

- After each fruit, the snake will increase 1 in size

- You lose when you tackle yourself or the board

- You win when you have the size of the board

- Use the arrow keys to move (it's no possible to move back)

- Press space or enter to pause / unpause

- After losing, the game should say "You lose", wait 2 seconds and go back to the main menu

## The game
- Should be implemented using Pygame library

- The main window should have the resolution 600x600 (don't let the user redimension it)

- It should run in 60FPS

## Development rules
- Develop unit tests to ensure that everything is working fine

- Follow the clean architecture and clean code standards, specially the DRY principle and Single Responsibility principle

- After each modification, update the AGENTS.md and check if it's updated