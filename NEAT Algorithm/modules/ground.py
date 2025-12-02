import pygame

SCREEN_WIDTH = 1100
GRAY = (83, 83, 83)

class Ground:
    def __init__(self):
        self.image = pygame.Surface((SCREEN_WIDTH, 20))
        self.image.fill(GRAY)
        self.rect = self.image.get_rect()
        self.rect.y = 380
        self.x = 0
        self.game_speed = 20

    def update(self):
        self.x -= self.game_speed
        if self.x < -SCREEN_WIDTH:
            self.x = 0

    def draw(self, SCREEN):
        SCREEN.blit(self.image, (self.x, self.rect.y))
        SCREEN.blit(self.image, (self.x + SCREEN_WIDTH, self.rect.y))
