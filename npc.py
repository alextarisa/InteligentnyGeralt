import pygame
import os
from obstacles import Obstacle
from halfObstacles import HalfObstacles
from constants import SQUARE_SIDE, GSIZE_H, GSIZE_W
import random


class Npc:
    def __init__(self, name, coordinates, screen):
        self.screen = screen
        self.name = name
        self.npc_coordinates = coordinates
        self.npc_image = pygame.image.load(os.path.join("NN_test", f"{name}.png")).convert_alpha()
        self.npc_image = pygame.transform.scale(self.npc_image, (SQUARE_SIDE,SQUARE_SIDE))
        self.rect = self.npc_image.get_rect(topleft=(self.npc_coordinates[0] * SQUARE_SIDE, self.npc_coordinates[1] * SQUARE_SIDE))
        self.obstacles = Obstacle(screen)
        self.halfObstacles = HalfObstacles(screen)
        self.met = False # czy wiedzmin spotkal juz tego npc

    def listof_npcs(screen):
        npcs = []
        for i in range(1,4):
            coordinates = (random.randint(0, GSIZE_W - 1), random.randint(0, GSIZE_H - 1))
            while coordinates in Obstacle(screen).obstacles_coordinates or any(npc.npc_coordinates == coordinates for npc in npcs) or coordinates in HalfObstacles(screen).halfObstacles_river_coordinates:
                coordinates = (random.randint(0, GSIZE_W - 1), random.randint(0, GSIZE_H - 1))
            new_npc = Npc("npc" + str(i), coordinates, screen)  
            npcs.append(new_npc)
        return npcs

    def draw_npc(self):
        self.screen.blit(self.npc_image, self.rect)
