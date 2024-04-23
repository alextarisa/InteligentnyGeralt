import pygame
from pygame.locals import K_LEFT, K_RIGHT, K_UP, K_DOWN, K_a, K_d, K_w, K_s
from constants import SQUARE_SIDE, GSIZE_H, GSIZE_W, SCREEN_WIDTH, SCREEN_HEIGHT

class Witcher(pygame.sprite.Sprite):
    def __init__(self, obstacles):
        super(Witcher, self).__init__()
        self.obstacles = obstacles
        self.witcher_image_left = pygame.image.load("Img/Witcher/geralt_left.png").convert_alpha()
        self.witcher_image_right = pygame.image.load("Img/Witcher/geralt_right.png").convert_alpha()
        self.witcher_image_up = pygame.image.load("Img/Witcher/geralt_up.png").convert_alpha()
        self.witcher_image_down = pygame.image.load("Img/Witcher/geralt_down.png").convert_alpha()
        self.witcher_image_left = pygame.transform.scale(self.witcher_image_left, (SQUARE_SIDE, SQUARE_SIDE))
        self.witcher_image_right = pygame.transform.scale(self.witcher_image_right, (SQUARE_SIDE, SQUARE_SIDE))
        self.witcher_image_up = pygame.transform.scale(self.witcher_image_up, (SQUARE_SIDE, SQUARE_SIDE))
        self.witcher_image_down = pygame.transform.scale(self.witcher_image_down, (SQUARE_SIDE, SQUARE_SIDE))
        self.direction = "right"  # Ustawiamy początkowy kierunek na "right"
        self.image = self.witcher_image_right  # Ustawiamy początkowy obraz na obraz patrzący w prawo
        # wspolrzedne wiedzmina w momencie zrespienia (0,100):
        self.x = 0
        self.y = 2
        self.rect = self.witcher_image_right.get_rect(topleft=(self.x * SQUARE_SIDE, self.y * SQUARE_SIDE))


    def update_image(self):
        if self.direction == "left":
            self.image = self.witcher_image_left
        elif self.direction == "right":
            self.image = self.witcher_image_right
        elif self.direction == "up":
            self.image = self.witcher_image_up
        elif self.direction == "down":
            self.image = self.witcher_image_down

    def move(self, event):
        new_x = self.x
        new_y = self.y
        
        if event.key == K_LEFT or event.key == K_a:
            new_x -= 1
            self.direction = "left"
        elif event.key == K_RIGHT or event.key == K_d:
            new_x += 1
            self.direction = "right"
        elif event.key == K_UP or event.key == K_w:
            new_y -= 1
            self.direction = "up"
        elif event.key == K_DOWN or event.key == K_s:
            new_y += 1
            self.direction = "down"

        # Sprawdź czy nowa pozycja mieści się w granicach planszy
        if 0 <= new_x < GSIZE_W and 0 <= new_y < GSIZE_H:
            # Utwórz prostokąt dla nowej pozycji
            new_rect = self.rect.move((new_x - self.x) * SQUARE_SIDE, (new_y - self.y) * SQUARE_SIDE)

            # Jesli nie ma kolizji to zaktualizuj pozycje
            if not any(sprite.rect.colliderect(new_rect) for sprite in self.obstacles):
                self.rect = new_rect
                self.x = new_x
                self.y = new_y

        self.update_image()


