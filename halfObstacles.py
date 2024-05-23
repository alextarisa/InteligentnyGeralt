import pygame
from constants import SQUARE_SIDE, BLUE, GREY

class HalfObstacles:
    def __init__(self, screen):
        self.screen = screen
        self.halfObstacles_river_coordinates = [
        (18,0),(18,1),(18,2),(16,3),(17,3),(18,3),(15,4),(16,4),(17,4),(15,5),(16,5),(14,6),(15,6),(14,7),(15,7),
        (14,8),(15,8),(15,9),(16,9),(17,9),(16,13),(17,13),(18,13),(15,14),(16,14),(17,14),(14,15),(15,15),(16,15),(14,16),(15,16),(16,16)
        ]
        self.halfObstacles_bush_coordinates = [
        (0,2),(1,2),(0,3),(1,3),(2,3),(0,4),(1,4),(2,4),(0,5),(1,5),(2,5),(2,8),(3,8),(2,9),(3,9),(12,0),(13,0),(1,16),(2,16),(3,16),(9,2),(6,3),(7,3),(8,3),(9,3),(6,4),(7,4),(8,4),(9,4),
        (8,10),(9,10),(10,10),(11,10),(8,11),(9,11),(10,11),(11,11),(8,12),(9,12),(10,12),(11,12),(8,13),(9,13),(10,13),(11,13),
        (23,1),(24,1),(23,2),(24,2),(23,3),(24,3),(24,3),(24,7),(32,1),(33,1),(31,2),(32,2),(33,2),(31,3),(32,3),(33,3),(32,4),(33,4),(29,10),
        (30,10),(31,10),(29,11),(30,11),(31,11),(29,12),(30,12),(29,13),(30,13),(29,14),(28,14),(27,14),(26,14),(25,14),(24,14),(23,14),(25,15),(24,15),(23,15)
        ]

    def draw_halfObstacles_river(self):
        for coord in self.halfObstacles_river_coordinates:
            x, y = coord
            pygame.draw.rect(self.screen, BLUE, (x * SQUARE_SIDE, y * SQUARE_SIDE, SQUARE_SIDE, SQUARE_SIDE))

    def draw_halfObstacles_bush(self):
        for coord in self.halfObstacles_bush_coordinates:
            x, y = coord
            pygame.draw.rect(self.screen, GREY, (x * SQUARE_SIDE, y * SQUARE_SIDE, SQUARE_SIDE, SQUARE_SIDE))

<<<<<<< HEAD
=======
    def river_coordinates(self):
        return self.halfObstacles_river_coordinates
    
    def bush_coordinates(self):
        return self.halfObstacles_bush_coordinates

>>>>>>> origin/Pawel


