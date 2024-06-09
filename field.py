import pygame
from constants import SQUARE_SIDE, SCREEN_WIDTH, SCREEN_HEIGHT, BLACK, GREEN, BFS_GOAL_X, BFS_GOAL_Y, CORAL
from obstacles import Obstacle
from halfObstacles import HalfObstacles
from zones import Zones
from ga import GA_COORDS
from witcher import Witcher
from monster import Monster

class Field():
    def __init__(self, screen):
        self.background_image = pygame.image.load("Img/Witcher/mapa.png")
        self.background_image = pygame.transform.scale(self.background_image, (SCREEN_WIDTH, SCREEN_HEIGHT))
        self.screen = screen
        self.obstacles = Obstacle(screen)
        self.halfObstacles = HalfObstacles(screen)
        self.zones = Zones(screen)
    

    def draw(self, screen, monsters, npcs):
        screen.blit(self.background_image, (0, 0))
        # Rysuj przeszkody
        # Rysuj cel bfsa
        pygame.draw.rect(self.screen, GREEN, (BFS_GOAL_X * SQUARE_SIDE, BFS_GOAL_Y * SQUARE_SIDE, SQUARE_SIDE, SQUARE_SIDE))

        self.obstacles.draw_obstacles()
        self.halfObstacles.draw_halfObstacles_river()
        self.halfObstacles.draw_halfObstacles_bush()
        #self.zones.draw_start_zones()
        #self.zones.draw_gryf_zones()
        #self.zones.draw_safe_zones()
        #self.zones.draw_bestie_zones()

        # Rysuj potwory
        for monster in monsters:
            monster.draw_monster()

        # Rysuj npc    
        for npc in npcs:
            npc.draw_npc()

        #for coord in GA_COORDS:
        #    x, y = coord
        #    pygame.draw.rect(self.screen, CORAL, (x * SQUARE_SIDE, y * SQUARE_SIDE, SQUARE_SIDE, SQUARE_SIDE))
   
        
        # Rysuj siatkę
        for x in range(0, SCREEN_WIDTH, SQUARE_SIDE):
            pygame.draw.line(screen, BLACK, (x, 0), (x, SCREEN_HEIGHT), 2)
        for y in range(0, SCREEN_HEIGHT, SQUARE_SIDE):
            pygame.draw.line(screen, BLACK, (0, y), (SCREEN_WIDTH, y), 2)