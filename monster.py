import pygame
import os
from oil import Oil
from constants import SQUARE_SIDE

MAX_MONSTERS = 6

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
        return [Monster("boar", level, "beast", monster_coordinates, "olej_vs_bestia", screen),
                Monster("bear", level, "beast", monster_coordinates, "olej_vs_bestia", screen),
                Monster("wolf", level, "beast", monster_coordinates, "olej_vs_bestia", screen),
                Monster("cursed", level, "cursed", monster_coordinates, "olej_vs_przeklety", screen),
                Monster("forktail", level, "draconid", monster_coordinates, "olej_vs_drakonid", screen),
                Monster("basilisk", level, "draconid", monster_coordinates, "olej_vs_drakonid", screen),
                Monster("siren", level, "hybrid", monster_coordinates, "olej_vs_hybryda", screen),
                Monster("succubus", level, "hybrid", monster_coordinates, "olej_vs_hybryda", screen),
                ]

