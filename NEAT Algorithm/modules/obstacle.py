import pygame
import random

class Obstacle:
    def __init__(self, image, type):
        self.image = image
        self.type = type
        self.rect = self.image.get_rect()
        self.rect.x = 1100 # Screen width + buffer
        
    def update(self, game_speed):
        self.rect.x -= game_speed
        # Return True if this obstacle should be removed
        return self.rect.x < -self.rect.width
            
    def draw(self, SCREEN):
        SCREEN.blit(self.image, (self.rect.x, self.rect.y))

class Cactus(Obstacle):
    def __init__(self, image_type=0):
        # Create better looking cactus sprite
        if image_type == 0:
            img = self.create_small_cactus()
        else:
            img = self.create_large_cactus()
        self.type = 0
        super().__init__(img, self.type)
        if image_type == 0:
            self.rect.y = 335  # Small cactus on ground (380 - 45 height)
        else:
            self.rect.y = 320  # Large cactus on ground (380 - 60 height)
    
    def create_small_cactus(self):
        """Create a small cactus sprite"""
        img = pygame.Surface((20, 45), pygame.SRCALPHA)
        # Main stem
        pygame.draw.rect(img, (34, 139, 34), (7, 10, 6, 35))
        # Arms
        pygame.draw.rect(img, (34, 139, 34), (3, 20, 4, 10))
        pygame.draw.rect(img, (34, 139, 34), (13, 20, 4, 10))
        # Spikes (small details)
        for i in range(5):
            pygame.draw.circle(img, (0, 100, 0), (7, 15 + i*6), 1)
            pygame.draw.circle(img, (0, 100, 0), (13, 15 + i*6), 1)
        return img
    
    def create_large_cactus(self):
        """Create a large cactus sprite"""
        img = pygame.Surface((30, 60), pygame.SRCALPHA)
        # Main stems
        pygame.draw.rect(img, (34, 139, 34), (8, 5, 7, 55))
        pygame.draw.rect(img, (34, 139, 34), (18, 15, 7, 45))
        # Arms
        pygame.draw.rect(img, (34, 139, 34), (3, 25, 5, 12))
        pygame.draw.rect(img, (34, 139, 34), (25, 30, 5, 12))
        # Spikes
        for i in range(8):
            pygame.draw.circle(img, (0, 100, 0), (8, 10 + i*6), 1)
            pygame.draw.circle(img, (0, 100, 0), (15, 10 + i*6), 1)
        return img

class Bird(Obstacle):
    def __init__(self):
        img = self.create_bird_sprite()
        self.type = 1
        super().__init__(img, self.type)
        # Random height - either high or low
        if random.randint(0, 1) == 0:
            self.rect.y = 250 # High flying
        else:
            self.rect.y = 300 # Lower flying
        self.index = 0
        self.animation_counter = 0
    
    def create_bird_sprite(self):
        """Create a bird sprite"""
        img = pygame.Surface((42, 36), pygame.SRCALPHA)
        # Body
        pygame.draw.ellipse(img, (30, 144, 255), (10, 12, 22, 12))
        # Head
        pygame.draw.circle(img, (30, 144, 255), (28, 15), 7)
        # Eye
        pygame.draw.circle(img, (255, 255, 255), (30, 14), 3)
        pygame.draw.circle(img, (0, 0, 0), (31, 14), 2)
        # Wings (basic)
        pygame.draw.polygon(img, (50, 164, 255), [(15, 15), (5, 10), (15, 20)])
        pygame.draw.polygon(img, (50, 164, 255), [(15, 15), (5, 20), (15, 20)])
        # Beak
        pygame.draw.polygon(img, (255, 140, 0), [(33, 16), (38, 15), (33, 19)])
        return img

    def draw(self, SCREEN):
        # Simple wing flapping animation
        self.animation_counter += 1
        if self.animation_counter % 10 == 0:
            self.index = 1 - self.index
        
        # Slight vertical movement for flying effect
        offset = 2 if self.index == 0 else -2
        SCREEN.blit(self.image, (self.rect.x, self.rect.y + offset))
