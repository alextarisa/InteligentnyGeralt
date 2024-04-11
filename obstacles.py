import pygame

class Obstacle(pygame.sprite.Sprite):
    def __init__(self, x, y, width, height):
        super().__init__()
        self.image = pygame.Surface((width, height))  # Tworzenie powierzchni przeszkody
        self.image.fill((255, 0, 0))  # Kolor czerwony dla przeszkody (możesz zmienić na inny)
        self.rect = self.image.get_rect(topleft=(x, y))  # Ustawienie pozycji przeszkody

