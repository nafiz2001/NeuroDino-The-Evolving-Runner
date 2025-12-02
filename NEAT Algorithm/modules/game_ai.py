import pygame
import sys
import random
import os
import neat
import pickle
from itertools import count

from modules.dino import Dinosaur
from modules.ground import Ground
from modules.obstacle import Cactus, Bird
from modules.settings import *
from modules.visualization import draw_neural_network
from modules.utils import CheckpointCleaner

# Global variable for population to be accessible if needed, though we try to keep it local
p = None

def eval_genomes(genomes, config):
    SCREEN = pygame.display.get_surface()
    try:
        clock = pygame.time.Clock()
        points = 0
        game_speed = 20
        
        obstacles = []
        dinos = []
        ge = []
        nets = []

        for genome_id, genome in genomes:
            genome.fitness = 0
            net = neat.nn.FeedForwardNetwork.create(genome, config)
            nets.append(net)
            dinos.append(Dinosaur())
            ge.append(genome)

        ground = Ground()
        font = pygame.font.Font('freesansbold.ttf', 20)
        font_large = pygame.font.Font('freesansbold.ttf', 36)
        font_small = pygame.font.Font('freesansbold.ttf', 16)

        def score():
            nonlocal points, game_speed
            points += 1
            if points % 100 == 0:
                game_speed += 1

        run = True
        best_genome_idx = 0
        
        while run and len(dinos) > 0:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    run = False
                    pygame.quit()
                    sys.exit()

            SCREEN.fill(WHITE)

            # Find best performer
            if len(ge) > 0:
                best_genome_idx = ge.index(max(ge, key=lambda x: x.fitness))

            for dinosaur in dinos:
                dinosaur.update()
                dinosaur.draw(SCREEN)

            if len(obstacles) == 0:
                rand = random.randint(0, 2)
                if rand == 0:
                    obstacles.append(Cactus(0))
                elif rand == 1:
                    obstacles.append(Cactus(1))
                else:
                    obstacles.append(Bird())

            # Update and draw obstacles
            obstacles_to_remove = []
            for i, obstacle in enumerate(obstacles):
                obstacle.draw(SCREEN)
                if obstacle.update(game_speed):
                    obstacles_to_remove.append(i)
                
                # Check collisions
                dinos_to_remove = []
                for x in range(len(dinos) - 1, -1, -1):
                    if dinos[x].rect.colliderect(obstacle.rect):
                        ge[x].fitness -= 1 # Penalty for dying
                        dinos_to_remove.append(x)
                
                # Remove collided dinos
                for x in dinos_to_remove:
                    dinos.pop(x)
                    nets.pop(x)
                    ge.pop(x)
            
            # Remove off-screen obstacles
            for i in reversed(obstacles_to_remove):
                obstacles.pop(i)

            # ENHANCED AI Logic with 8 inputs
            for x, dinosaur in enumerate(dinos):
                # Base survival fitness - INCREASED for fine-tuning
                ge[x].fitness += 1.0 
                
                # Apply jump physics if currently jumping
                if dinosaur.dino_jump:
                    dinosaur.jump()

                if len(obstacles) > 0:
                    obstacle_idx = 0
                    for i, obs in enumerate(obstacles):
                        if obs.rect.x + obs.rect.width >= dinosaur.rect.x:
                            obstacle_idx = i
                            break
                    
                    if obstacle_idx < len(obstacles):
                        # Current obstacle data
                        distance = obstacles[obstacle_idx].rect.x - dinosaur.rect.x
                        obs_height = obstacles[obstacle_idx].rect.height
                        obs_y = obstacles[obstacle_idx].rect.y
                        obstacle_type = obstacles[obstacle_idx].type
                        
                        # Normalized inputs
                        norm_distance = min(distance / 500.0, 1.0)
                        
                        # Lookahead for next obstacle
                        next_obs_distance = 1.0
                        next_obs_type = 0
                        if obstacle_idx + 1 < len(obstacles):
                            next_obs_distance = min((obstacles[obstacle_idx + 1].rect.x - dinosaur.rect.x) / 800.0, 1.0)
                            next_obs_type = obstacles[obstacle_idx + 1].type
                        
                        velocity_factor = game_speed / 30.0
                        
                        # 8 Enhanced Inputs
                        inputs = (
                            norm_distance,
                            obs_height / 60.0,
                            obs_y / 380.0,
                            float(obstacle_type),
                            velocity_factor,
                            dinosaur.rect.y / 380.0,
                            next_obs_distance,
                            float(next_obs_type)
                        )
                        
                        output = nets[x].activate(inputs)

                        # Smart decision making
                        # REMOVED BONUSES for fine-tuning - pure survival
                        if output[0] > 0.5 and not dinosaur.dino_jump:
                            dinosaur.dino_jump = True
                            dinosaur.dino_run = False
                            dinosaur.dino_duck = False
                        elif output[1] > 0.5 and not dinosaur.dino_jump:
                            dinosaur.dino_duck = True
                            dinosaur.dino_run = False
                            dinosaur.dino_jump = False
                        elif not dinosaur.dino_jump:  # Only change to run if not jumping
                            dinosaur.dino_run = True
                            dinosaur.dino_jump = False
                            dinosaur.dino_duck = False

            ground.draw(SCREEN)
            ground.update()
            score()
            
            # Enhanced Stats Display
            # Need to access population generation, but it's not passed directly to eval_genomes
            # We can use p.generation if p is global, or just skip it for now.
            # Let's use p.generation if available
            if p:
                gen_text = font_large.render(f'Gen: {p.generation}', True, BLACK)
                SCREEN.blit(gen_text, (20, 20))
            
            alive_count = len(dinos)
            color = GREEN if alive_count > 250 else ORANGE if alive_count > 100 else RED
            alive_text = font_large.render(f'Alive: {alive_count}', True, color)
            SCREEN.blit(alive_text, (20, 65))
            
            score_text = font.render(f'Score: {points}', True, BLACK)
            SCREEN.blit(score_text, (20, 115))
            
            speed_text = font.render(f'Speed: {game_speed}', True, BLACK)
            SCREEN.blit(speed_text, (20, 145))
            
            if len(ge) > 0:
                best_fitness = max([g.fitness for g in ge])
                fitness_text = font_small.render(f'Best Fitness: {best_fitness:.1f}', True, BLACK)
                SCREEN.blit(fitness_text, (20, 175))
            
            # Neural Network Visualization
            if len(nets) > 0 and best_genome_idx < len(nets):
                nn_title = font.render('Best Brain (8 inputs)', True, BLACK)
                SCREEN.blit(nn_title, (800, 20))
                
                draw_neural_network(SCREEN, nets[best_genome_idx], 800, 50, 280, 180)
                
                # Show current decision
                if len(obstacles) > 0 and best_genome_idx < len(dinos):
                    obstacle_idx = 0
                    for i, obs in enumerate(obstacles):
                        if obs.rect.x + obs.rect.width >= dinos[best_genome_idx].rect.x:
                            obstacle_idx = i
                            break
                    
                    if obstacle_idx < len(obstacles):
                        distance = obstacles[obstacle_idx].rect.x - dinos[best_genome_idx].rect.x
                        obs_height = obstacles[obstacle_idx].rect.height
                        obs_y = obstacles[obstacle_idx].rect.y
                        obstacle_type = obstacles[obstacle_idx].type
                        norm_distance = min(distance / 500.0, 1.0)
                        next_obs_distance = 1.0
                        next_obs_type = 0
                        if obstacle_idx + 1 < len(obstacles):
                            next_obs_distance = min((obstacles[obstacle_idx + 1].rect.x - dinos[best_genome_idx].rect.x) / 800.0, 1.0)
                            next_obs_type = obstacles[obstacle_idx + 1].type
                        velocity_factor = game_speed / 30.0
                        
                        inputs = (norm_distance, obs_height / 60.0, obs_y / 380.0, float(obstacle_type),
                                 velocity_factor, dinos[best_genome_idx].rect.y / 380.0, next_obs_distance, float(next_obs_type))
                        output = nets[best_genome_idx].activate(inputs)
                        
                        decision_text = font_small.render(f'Jump: {output[0]:.2f}', True, BLACK)
                        SCREEN.blit(decision_text, (800, 240))
                        decision_text2 = font_small.render(f'Duck: {output[1]:.2f}', True, BLACK)
                        SCREEN.blit(decision_text2, (800, 260))

            clock.tick(30)
            pygame.display.update()
            
    except Exception as e:
        import traceback
        with open("game_error.log", "w") as f:
            f.write(f"{str(e)}\n\n{traceback.format_exc()}")
        print(f"Error occurred! Check game_error.log")
        raise

def run_neat(config_path, pop_size=None):
    global p
    config = neat.config.Config(neat.DefaultGenome, neat.DefaultReproduction,
                                neat.DefaultSpeciesSet, neat.DefaultStagnation,
                                config_path)
    
    if pop_size:
        config.pop_size = pop_size

    # Check for checkpoints to resume training
    checkpoint_files = [f for f in os.listdir('.') if f.startswith('neat-checkpoint-')]
    if checkpoint_files:
        # Find the latest checkpoint based on the number suffix
        latest_checkpoint = max(checkpoint_files, key=lambda x: int(x.split('-')[-1]))
        print(f"Resuming training from checkpoint: {latest_checkpoint}")
        p = neat.Checkpointer.restore_checkpoint(latest_checkpoint)
        p.config = config # Apply the current config (with new pop_size) to the restored population
        
        # Safe-guard: Update node_indexer to prevent ID collisions
        max_node_id = 0
        for genome in p.population.values():
            if genome.nodes:
                max_node_id = max(max_node_id, max(genome.nodes.keys()))
        
        p.config.genome_config.node_indexer = count(max_node_id + 1)
        
        # FORCE RESIZE
        if len(p.population) > config.pop_size:
            print(f"Resizing population from {len(p.population)} to {config.pop_size}...")
            new_pop = dict(list(p.population.items())[:config.pop_size])
            p.population = new_pop
            
            # Re-speciate
            print("Re-speciating to match resized population...")
            p.species = neat.DefaultSpeciesSet(p.config.species_set_config, p.reporters)
            p.species.speciate(p.config, p.population, p.generation)
            
        elif len(p.population) < config.pop_size:
            print(f"Population will increase from {len(p.population)} to {config.pop_size} in next generation.")
        
        # Cleanup older checkpoints immediately
        for f in checkpoint_files:
            if f != latest_checkpoint:
                try:
                    os.remove(f)
                except:
                    pass
    else:
        print("Starting fresh training...")
        p = neat.Population(config)

    p.add_reporter(neat.StdOutReporter(True))
    stats = neat.StatisticsReporter()
    p.add_reporter(stats)
    
    # Save a checkpoint every 1 generation
    p.add_reporter(neat.Checkpointer(1))
    # Clean up old checkpoints
    p.add_reporter(CheckpointCleaner())

    # Run for up to 50 generations
    winner = p.run(eval_genomes, 50)
    
    with open("winner.pkl", "wb") as f:
        pickle.dump(winner, f)
    
    print("\n🎉 Training Complete! Best genome saved to winner.pkl")
