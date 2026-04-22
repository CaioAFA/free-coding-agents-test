#!/usr/bin/env python3
"""
Entry point for the Snake Game!
"""

import sys
import os

# Add the snake_directory to the path so we can import from it
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'snake_directory'))

from main import main

if __name__ == "__main__":
    main()
