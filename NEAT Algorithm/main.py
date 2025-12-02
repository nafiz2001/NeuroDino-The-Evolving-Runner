import pygame
import os
from modules.menu import menu
from modules.settings import SCREEN_WIDTH, SCREEN_HEIGHT
from modules.utils import CheckpointCleaner # Required for unpickling old checkpoints

if __name__ == "__main__":
    pygame.init()
    # Initialize the screen here so it's available globally via pygame.display.get_surface()
    SCREEN = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("Chrome Dinosaur AI - NEAT")
    
    # Start the menu
    menu()
