import pygame
from constants import GSIZE_H, GSIZE_W, WIDTH, HEIGHT, MARGIN, SCREEN_WIDTH, SCREEN_HEIGHT, DBROWN, BROWN, BLACK
from obstacles import Obstacle

class Field(pygame.sprite.Sprite):
    def __init__(self):
        super(Field, self).__init__()
        self.background_image = pygame.image.load("Img/Witcher/mapa.png")
        self.background_image = pygame.transform.scale(self.background_image, (SCREEN_WIDTH, SCREEN_HEIGHT))
        self.obstacles = pygame.sprite.Group()  # Grupa dla przeszkód

        # Funkcja dodająca przeszkodę
        def add_obstacle(x_start, x_end, y_start, y_end):
            for x in range(x_start, x_end, 50):
                for y in range(y_start, y_end, 50):
                    self.add_obstacle(x, y, 50, 50)

        # Dodawanie przeszkód zgodnie z podanymi wymiarami
        add_obstacle(0, 200, 0, 50)
        add_obstacle(0, 200, 50, 100)
        add_obstacle(100, 200, 100, 150)
        add_obstacle(0, 100, 350, 500)
        add_obstacle(50, 150, 650, 750)
        add_obstacle(0, 50, 700, 850)
        add_obstacle(300, 450, 50, 150)
        add_obstacle(600, 1000, 0, 100)
        add_obstacle(850, 950, 100, 150)
        add_obstacle(800, 950, 150, 200)
        add_obstacle(750, 900, 200, 250)
        add_obstacle(700, 850, 250, 300)
        add_obstacle(650, 850, 300, 350)
        add_obstacle(650, 950, 350, 400)
        add_obstacle(700, 950, 400, 500)
        add_obstacle(750, 1000, 500, 550)
        add_obstacle(850, 1000, 600, 650)
        add_obstacle(750, 800, 600, 650)
        add_obstacle(700, 950, 650, 700)
        add_obstacle(750, 900, 700, 750)
        add_obstacle(700, 850, 750, 850)
        add_obstacle(1150, 1300, 0, 50)
        add_obstacle(1250, 1300, 50, 100)
        add_obstacle(1500, 1700, 0, 100)
        add_obstacle(1550, 1600, 350, 400)
        add_obstacle(1550, 1700, 400, 850)
        add_obstacle(1450, 1550, 400, 450)
        add_obstacle(1450, 1500, 450, 500)
        add_obstacle(1500, 1550, 650, 800)


    def add_obstacle(self, x, y, width, height):
        obstacle = Obstacle(x, y, width, height)
        self.obstacles.add(obstacle)

    def draw(self, screen):
        screen.blit(self.background_image, (0, 0))
        
        # Rysuj przeszkody
        self.obstacles.draw(screen)
        
        # Rysuj siatkę
        for x in range(0, SCREEN_WIDTH, WIDTH):
            pygame.draw.line(screen, BLACK, (x, 0), (x, SCREEN_HEIGHT), 2)
        for y in range(0, SCREEN_HEIGHT, HEIGHT):
            pygame.draw.line(screen, BLACK, (0, y), (SCREEN_WIDTH, y), 2)
