import pygame
import sys
import random
from modules.dino import Dinosaur
from modules.ground import Ground
from modules.obstacle import Cactus, Bird
from modules.settings import *

def play_manual():
    SCREEN = pygame.display.get_surface()
    clock = pygame.time.Clock()
    points = 0
    game_speed = 20
    
    dinosaur = Dinosaur()
    ground = Ground()
    obstacles = []
    
    font = pygame.font.Font('freesansbold.ttf', 20)
    
    def score():
        nonlocal points, game_speed
        points += 1
        if points % 100 == 0:
            game_speed += 1
        text = font.render(f'Score: {points}', True, BLACK)
        SCREEN.blit(text, (20, 20))

    run = True
    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE or event.key == pygame.K_UP:
                    if not dinosaur.dino_jump:
                        dinosaur.dino_jump = True
                        dinosaur.dino_run = False
                        dinosaur.dino_duck = False
                elif event.key == pygame.K_DOWN:
                    if not dinosaur.dino_jump:
                        dinosaur.dino_duck = True
                        dinosaur.dino_run = False
            
            if event.type == pygame.KEYUP:
                if event.key == pygame.K_DOWN:
                    dinosaur.dino_duck = False
                    dinosaur.dino_run = True

        SCREEN.fill(WHITE)

        dinosaur.update()
        dinosaur.draw(SCREEN)
        
        if dinosaur.dino_jump:
            dinosaur.jump()

        if len(obstacles) == 0:
            rand = random.randint(0, 2)
            if rand == 0:
                obstacles.append(Cactus(0))
            elif rand == 1:
                obstacles.append(Cactus(1))
            else:
                obstacles.append(Bird())

        obstacles_to_remove = []
        for i, obstacle in enumerate(obstacles):
            obstacle.draw(SCREEN)
            if obstacle.update(game_speed):
                obstacles_to_remove.append(i)
            
            if dinosaur.rect.colliderect(obstacle.rect):
                # Game Over
                game_over_text = font.render("GAME OVER! Press R to Restart, M for Menu", True, BLACK)
                SCREEN.blit(game_over_text, (SCREEN_WIDTH // 2 - 200, SCREEN_HEIGHT // 2))
                pygame.display.update()
                
                waiting = True
                while waiting:
                    for event in pygame.event.get():
                        if event.type == pygame.QUIT:
                            pygame.quit()
                            sys.exit()
                        if event.type == pygame.KEYDOWN:
                            if event.key == pygame.K_r:
                                return "RESTART"
                            if event.key == pygame.K_m:
                                return "MENU"

        for i in reversed(obstacles_to_remove):
            obstacles.pop(i)

        ground.draw(SCREEN)
        ground.update()
        score()

        clock.tick(30)
        pygame.display.update()
