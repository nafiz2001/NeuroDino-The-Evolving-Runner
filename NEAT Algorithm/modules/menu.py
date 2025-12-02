import pygame
import sys
import os
from modules.settings import *
from modules.utils import get_current_pop_size, update_config_file
from modules.game_manual import play_manual
from modules.game_ai import run_neat

def get_pop_size_input(default_val=50):
    SCREEN = pygame.display.get_surface()
    font = pygame.font.Font('freesansbold.ttf', 32)
    user_text = str(default_val)
    input_rect = pygame.Rect(SCREEN_WIDTH // 2 - 100, SCREEN_HEIGHT // 2, 200, 50)
    color_active = pygame.Color('lightskyblue3')
    color_passive = pygame.Color('gray15')
    color = color_passive
    active = True
    
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                if input_rect.collidepoint(event.pos):
                    active = True
                else:
                    active = False
            if event.type == pygame.KEYDOWN:
                if active:
                    if event.key == pygame.K_RETURN:
                        try:
                            val = int(user_text)
                            return val
                        except ValueError:
                            return default_val
                    elif event.key == pygame.K_BACKSPACE:
                        user_text = user_text[:-1]
                    else:
                        user_text += event.unicode
        
        SCREEN.fill(WHITE)
        
        prompt_surf = font.render("Enter Population Size:", True, BLACK)
        SCREEN.blit(prompt_surf, (SCREEN_WIDTH // 2 - 180, SCREEN_HEIGHT // 2 - 60))
        
        if active:
            color = color_active
        else:
            color = color_passive
            
        pygame.draw.rect(SCREEN, color, input_rect, 2)
        text_surface = font.render(user_text, True, BLACK)
        SCREEN.blit(text_surface, (input_rect.x + 5, input_rect.y + 5))
        
        input_rect.w = max(200, text_surface.get_width() + 10)
        
        pygame.display.flip()

def menu():
    SCREEN = pygame.display.get_surface()
    font = pygame.font.Font('freesansbold.ttf', 30)
    
    # Go up one level from modules/ to get to project root
    local_dir = os.path.dirname(os.path.dirname(__file__))
    config_path = os.path.join(local_dir, 'config-feedforward.txt')
    
    run = True
    while run:
        SCREEN.fill(WHITE)
        title = font.render("Chrome Dinosaur AI - NEAT", True, BLACK)
        
        # Get mouse position
        mouse_pos = pygame.mouse.get_pos()
        
        # Define buttons
        option1_rect = pygame.Rect(SCREEN_WIDTH // 2 - 100, 250, 300, 40)
        option2_rect = pygame.Rect(SCREEN_WIDTH // 2 - 100, 300, 300, 40)
        
        # Check hover
        color1 = BLACK
        color2 = BLACK
        if option1_rect.collidepoint(mouse_pos):
            color1 = BLUE
        if option2_rect.collidepoint(mouse_pos):
            color2 = BLUE
            
        option1 = font.render("1. Train AI", True, color1)
        option2 = font.render("2. Play Manually", True, color2)
        
        SCREEN.blit(title, (SCREEN_WIDTH // 2 - 200, 150))
        SCREEN.blit(option1, (option1_rect.x, option1_rect.y))
        SCREEN.blit(option2, (option2_rect.x, option2_rect.y))
        
        pygame.display.update()
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
                pygame.quit()
                sys.exit()
            
            if event.type == pygame.MOUSEBUTTONDOWN:
                if option1_rect.collidepoint(event.pos):
                    current_pop = get_current_pop_size(config_path)
                    pop_size = get_pop_size_input(current_pop)
                    update_config_file(config_path, pop_size)
                    run_neat(config_path, pop_size)
                if option2_rect.collidepoint(event.pos):
                    action = play_manual()
                    while action == "RESTART":
                        action = play_manual()
            
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_1:
                    current_pop = get_current_pop_size(config_path)
                    pop_size = get_pop_size_input(current_pop)
                    update_config_file(config_path, pop_size)
                    run_neat(config_path, pop_size)
                if event.key == pygame.K_2:
                    action = play_manual()
                    while action == "RESTART":
                        action = play_manual()
