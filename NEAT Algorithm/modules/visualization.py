import pygame

BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
BLUE = (30, 144, 255)
RED = (220, 20, 60)

def draw_neural_network(screen, net, x, y, width, height):
    """Draw a visualization of the neural network with 8 inputs"""
    # Draw background
    pygame.draw.rect(screen, (240, 240, 240), (x, y, width, height))
    pygame.draw.rect(screen, BLACK, (x, y, width, height), 2)
    
    # Input layer positions (8 inputs now)
    input_y_positions = []
    input_count = 8
    input_spacing = height / (input_count + 1)
    for i in range(input_count):
        input_y_positions.append(y + input_spacing * (i + 1))
    
    # Output layer positions
    output_y_positions = []
    output_count = 2
    output_spacing = height / (output_count + 1)
    for i in range(output_count):
        output_y_positions.append(y + output_spacing * (i + 1))
    
    input_x = x + 30
    output_x = x + width - 30
    
    # Draw connections
    for in_y in input_y_positions:
        for out_y in output_y_positions:
            pygame.draw.line(screen, (200, 200, 200), (input_x, in_y), (output_x, out_y), 1)
    
    # Draw input nodes
    for i, in_y in enumerate(input_y_positions):
        pygame.draw.circle(screen, BLUE, (input_x, int(in_y)), 6)
        pygame.draw.circle(screen, BLACK, (input_x, int(in_y)), 6, 1)
    
    # Draw output nodes
    for i, out_y in enumerate(output_y_positions):
        pygame.draw.circle(screen, RED, (output_x, int(out_y)), 8)
        pygame.draw.circle(screen, BLACK, (output_x, int(out_y)), 8, 1)
    
    # Labels (smaller font for 8 inputs)
    font_small = pygame.font.Font('freesansbold.ttf', 10)
    labels_input = ["NDist", "ObsH", "ObsY", "Type", "Vel", "DinoY", "Next", "NType"]
    labels_output = ["Jump", "Duck"]
    
    for i, label in enumerate(labels_input):
        text = font_small.render(label, True, BLACK)
        screen.blit(text, (input_x + 12, int(input_y_positions[i]) - 5))
    
    for i, label in enumerate(labels_output):
        text = font_small.render(label, True, BLACK)
        screen.blit(text, (output_x - 35, int(output_y_positions[i]) - 6))
