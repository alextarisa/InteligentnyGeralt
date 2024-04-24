import pygame
from constants import GSIZE_H, GSIZE_W, SQUARE_SIDE, SCREEN_WIDTH, SCREEN_HEIGHT, DBROWN, BROWN, BLACK
from obstacles import Obstacle

class Field():
    def __init__(self, screen):
        self.background_image = pygame.image.load("Img/Witcher/mapa.png")
        self.background_image = pygame.transform.scale(self.background_image, (SCREEN_WIDTH, SCREEN_HEIGHT))
        self.screen = screen
        self.obstacles = Obstacle(screen)
    

    def draw(self, screen):
        screen.blit(self.background_image, (0, 0))
        # Rysuj przeszkody
        self.obstacles.draw_obstacles()
        
        # Rysuj siatkę
        for x in range(0, SCREEN_WIDTH, SQUARE_SIDE):
            pygame.draw.line(screen, BLACK, (x, 0), (x, SCREEN_HEIGHT), 2)
        for y in range(0, SCREEN_HEIGHT, SQUARE_SIDE):
            pygame.draw.line(screen, BLACK, (0, y), (SCREEN_WIDTH, y), 2)

        

   
        
        