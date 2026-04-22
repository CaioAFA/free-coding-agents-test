#!/usr/bin/env python3
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "snake_game", "src"))

from game import Game


def main():
    game = Game()
    game.run()


if __name__ == "__main__":
    main()