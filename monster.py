import pygame
import os
from oil import Oil
from constants import SQUARE_SIDE

class Monster(Oil):
    def __init__(self, name, level, monster_type, coordinates, susceptibility, screen):
        super().__init__(susceptibility)
        self.screen = screen
        self.name = name
        self.level = level
        self.type = monster_type
        self.monster_coordinates = coordinates
        self.monster_image = pygame.image.load(os.path.join("Img", "Monsters", f"{name}.png")).convert_alpha()
        self.monster_image = pygame.transform.scale(self.monster_image, (SQUARE_SIDE,SQUARE_SIDE))
        self.rect = self.monster_image.get_rect(topleft=(self.monster_coordinates[0] * SQUARE_SIDE, self.monster_coordinates[1] * SQUARE_SIDE))

    def draw_monster(self):
        self.screen.blit(self.monster_image, self.rect)

    def monster_types(level, monster_coordinates,screen):
        return [Monster("beast", level, "beast", monster_coordinates, "olej_vs_bestia", screen),
            Monster("cursed", level, "cursed", monster_coordinates, "olej_vs_przeklety", screen),
            Monster("draconid", level, "draconid", monster_coordinates, "olej_vs_drakonid", screen),]

