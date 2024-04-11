import pygame
from constants import GSIZE_H, GSIZE_W, WIDTH, HEIGHT, MARGIN, SCREEN_WIDTH, SCREEN_HEIGHT, DBROWN, BROWN, BLACK

class Field(pygame.sprite.Sprite):
    def __init__(self):
        super(Field, self).__init__()
        self.background_image = pygame.image.load("Img/Witcher/mapa.png")
        self.background_image = pygame.transform.scale(self.background_image, (SCREEN_WIDTH, SCREEN_HEIGHT))
        
    def draw(self, screen):
        screen.blit(self.background_image, (0, 0))
        
        # Draw grid
        for x in range(0, SCREEN_WIDTH, WIDTH):
            pygame.draw.line(screen, BLACK, (x, 0), (x, SCREEN_HEIGHT), 2)
        for y in range(0, SCREEN_HEIGHT, HEIGHT):
            pygame.draw.line(screen, BLACK, (0, y), (SCREEN_WIDTH, y), 2)