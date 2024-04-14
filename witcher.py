import pygame
from pygame.locals import K_LEFT, K_RIGHT, K_UP, K_DOWN, K_a, K_d, K_w, K_s
from constants import WIDTH, HEIGHT, MARGIN, SCREEN_WIDTH, SCREEN_HEIGHT

class Witcher(pygame.sprite.Sprite):
    def __init__(self, obstacles):
        super(Witcher, self).__init__()
        self.obstacles = obstacles
        self.witcher_image_left = pygame.image.load("Img/Witcher/geralt_left.png").convert_alpha()
        self.witcher_image_right = pygame.image.load("Img/Witcher/geralt_right.png").convert_alpha()
        self.witcher_image_up = pygame.image.load("Img/Witcher/geralt_up.png").convert_alpha()
        self.witcher_image_down = pygame.image.load("Img/Witcher/geralt_down.png").convert_alpha()
        self.witcher_image_left = pygame.transform.scale(self.witcher_image_left, (WIDTH, HEIGHT))
        self.witcher_image_right = pygame.transform.scale(self.witcher_image_right, (WIDTH, HEIGHT))
        self.witcher_image_up = pygame.transform.scale(self.witcher_image_up, (WIDTH, HEIGHT))
        self.witcher_image_down = pygame.transform.scale(self.witcher_image_down, (WIDTH, HEIGHT))
        self.rect = self.witcher_image_right.get_rect(topleft=(0, 100))
        self.direction = "right"  # Ustawiamy początkowy kierunek na "right"
        self.image = self.witcher_image_right  # Ustawiamy początkowy obraz na obraz patrzący w prawo
        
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
        old_rect = self.rect.copy()  # Zapamiętaj poprzedni prostokąt przed ruchem
        if event.key == K_LEFT or event.key == K_a:
            self.rect.move_ip(-WIDTH - MARGIN, 0)
            self.direction = "left"
        elif event.key == K_RIGHT or event.key == K_d:
            self.rect.move_ip(WIDTH + MARGIN, 0)
            self.direction = "right"
        elif event.key == K_UP or event.key == K_w:
            self.rect.move_ip(0, -HEIGHT - MARGIN)
            self.direction = "up"
        elif event.key == K_DOWN or event.key == K_s:
            self.rect.move_ip(0, HEIGHT + MARGIN)
            self.direction = "down"

        # Ensure Witcher stays within the screen bounds
        self.rect.left = max(self.rect.left, MARGIN)
        self.rect.top = max(self.rect.top, MARGIN)
        self.rect.right = min(self.rect.right, SCREEN_WIDTH - MARGIN)
        self.rect.bottom = min(self.rect.bottom, SCREEN_HEIGHT - MARGIN)

        self.update_image()

        # Sprawdź kolizję z przeszkodami
        if pygame.sprite.spritecollideany(self, self.obstacles):
            # Jeśli jest kolizja, przywróć poprzednią pozycję Wiedźmina
            self.rect = old_rect
