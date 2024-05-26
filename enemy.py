import pygame
import os
from constants import SQUARE_SIDE

class Enemy():
    def __init__(self, name, coordinates, screen):
        self.screen = screen
        self.name = name
        self.enemy_coordinates = coordinates
        self.enemy_image = pygame.image.load(os.path.join("NN_test", f"{name}.png")).convert_alpha()
        self.enemy_image = pygame.transform.scale(self.enemy_image, (SQUARE_SIDE,SQUARE_SIDE))
        self.rect = self.enemy_image.get_rect(topleft=(self.enemy_coordinates[0] * SQUARE_SIDE, self.enemy_coordinates[1] * SQUARE_SIDE))

    def draw_enemy(self):
        self.screen.blit(self.enemy_image, self.rect)