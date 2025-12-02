import pygame

class Dinosaur:
    X_POS = 80
    Y_POS = 333  # Aligned to ground at 380 (380 - 47 height)
    JUMP_VEL = 8.5

    def __init__(self):
        # Create a better looking dinosaur sprite
        self.running_img = self.create_running_sprite()
        self.jumping_img = self.create_jumping_sprite()
        self.ducking_img = self.create_ducking_sprite()
        
        self.image = self.running_img
        self.rect = self.image.get_rect()
        self.rect.x = self.X_POS
        self.rect.y = self.Y_POS
        
        self.dino_jump = False
        self.dino_run = True
        self.dino_duck = False
        
        self.jump_vel = self.JUMP_VEL
    
    def create_running_sprite(self):
        """Create a better looking running dinosaur sprite"""
        img = pygame.Surface((44, 47), pygame.SRCALPHA)
        # Body
        pygame.draw.ellipse(img, (60, 60, 60), (10, 15, 25, 20))
        # Head
        pygame.draw.circle(img, (70, 70, 70), (32, 12), 10)
        # Eye
        pygame.draw.circle(img, (255, 255, 255), (35, 10), 3)
        pygame.draw.circle(img, (0, 0, 0), (36, 10), 2)
        # Legs
        pygame.draw.rect(img, (60, 60, 60), (15, 35, 4, 12))
        pygame.draw.rect(img, (60, 60, 60), (25, 35, 4, 12))
        # Tail
        pygame.draw.polygon(img, (60, 60, 60), [(10, 20), (5, 25), (10, 30)])
        return img
    
    def create_jumping_sprite(self):
        """Create a jumping dinosaur sprite"""
        img = pygame.Surface((44, 47), pygame.SRCALPHA)
        # Body
        pygame.draw.ellipse(img, (60, 60, 60), (10, 15, 25, 20))
        # Head
        pygame.draw.circle(img, (70, 70, 70), (32, 12), 10)
        # Eye
        pygame.draw.circle(img, (255, 255, 255), (35, 10), 3)
        pygame.draw.circle(img, (0, 0, 0), (36, 10), 2)
        # Legs (bent for jumping)
        pygame.draw.rect(img, (60, 60, 60), (15, 30, 4, 10))
        pygame.draw.rect(img, (60, 60, 60), (25, 30, 4, 10))
        # Tail
        pygame.draw.polygon(img, (60, 60, 60), [(10, 20), (5, 25), (10, 30)])
        return img
    
    def create_ducking_sprite(self):
        """Create a ducking dinosaur sprite"""
        img = pygame.Surface((59, 30), pygame.SRCALPHA)
        # Body (elongated)
        pygame.draw.ellipse(img, (60, 60, 60), (10, 10, 35, 15))
        # Head (lower)
        pygame.draw.circle(img, (70, 70, 70), (42, 15), 8)
        # Eye
        pygame.draw.circle(img, (255, 255, 255), (44, 13), 2)
        pygame.draw.circle(img, (0, 0, 0), (45, 13), 1)
        # Legs
        pygame.draw.rect(img, (60, 60, 60), (20, 20, 3, 8))
        pygame.draw.rect(img, (60, 60, 60), (30, 20, 3, 8))
        # Tail
        pygame.draw.polygon(img, (60, 60, 60), [(10, 15), (5, 18), (10, 21)])
        return img
        
    def update(self, userInput=None):
        if self.dino_jump:
            self.jump()
        if self.dino_duck:
            self.duck()
        if self.dino_run:
            self.run()

        # Only process user input if provided (for manual control)
        if userInput is not None and len(userInput) > 0:
            if userInput[pygame.K_UP] and not self.dino_jump:
                self.dino_jump = True
                self.dino_run = False
                self.dino_duck = False
            elif userInput[pygame.K_DOWN] and not self.dino_jump:
                self.dino_duck = True
                self.dino_run = False
                self.dino_jump = False
            elif not (self.dino_jump or userInput[pygame.K_DOWN]):
                self.dino_run = True
                self.dino_duck = False

    def run(self):
        self.image = self.running_img
        # Update rect size but preserve position
        old_x = self.rect.x
        old_y = self.rect.y
        self.rect = self.image.get_rect()
        self.rect.x = old_x
        self.rect.y = self.Y_POS  # Reset to ground level

    def duck(self):
        self.image = self.ducking_img
        # Update rect size but preserve position
        old_x = self.rect.x
        self.rect = self.image.get_rect()
        self.rect.x = old_x
        self.rect.y = self.Y_POS + 20  # Lower position for ducking

    def jump(self):
        """Apply jump physics - only when actually jumping"""
        if self.dino_jump:
            self.image = self.jumping_img
            self.rect.y -= self.jump_vel * 4
            self.jump_vel -= 0.8
            
            # Land when velocity becomes negative enough
            if self.jump_vel < -self.JUMP_VEL:
                self.dino_jump = False
                self.jump_vel = self.JUMP_VEL
                self.rect.y = self.Y_POS
                self.dino_run = True  # Return to running after landing

    def draw(self, SCREEN):
        SCREEN.blit(self.image, (self.rect.x, self.rect.y))
