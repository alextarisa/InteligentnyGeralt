import pygame
from constants import GSIZE_H, GSIZE_W, SQUARE_SIDE, SCREEN_WIDTH, SCREEN_HEIGHT, DBROWN, BROWN, BLACK
from obstacles import Obstacle, create_obstacles

class Field(pygame.sprite.Sprite):
    def __init__(self):
        super(Field, self).__init__()
        self.background_image = pygame.image.load("Img/Witcher/mapa.png")
        self.background_image = pygame.transform.scale(self.background_image, (SCREEN_WIDTH, SCREEN_HEIGHT))
        self.obstacles = pygame.sprite.Group()  # Grupa dla przeszkód
        

    def add_obstacle(self, x, y, width, height):
        obstacle = Obstacle(x, y, width, height)
        self.obstacles.add(obstacle)

    def draw(self, screen):
        self.screen.blit(self.background_image, (0, 0))
        
        # Rysuj przeszkody
        self.obstacles.draw(screen)
        
        # Rysuj siatkę
        for x in range(0, SCREEN_WIDTH, SQUARE_SIDE):
            pygame.draw.line(screen, BLACK, (x, 0), (x, SCREEN_HEIGHT), 2)
        for y in range(0, SCREEN_HEIGHT, SQUARE_SIDE):
            pygame.draw.line(screen, BLACK, (0, y), (SCREEN_WIDTH, y), 2)

        create_obstacles(self)