import pygame
import random
from constants import GSIZE_H, GSIZE_W, SQUARE_SIDE, SCREEN_WIDTH, SCREEN_HEIGHT, BLACK, GREEN, BFS_GOAL_X, BFS_GOAL_Y
from obstacles import Obstacle
from monster import Monster
from witcher import Witcher

class Field():
    def __init__(self, screen):
        self.background_image = pygame.image.load("Img/Witcher/mapa.png")
        self.background_image = pygame.transform.scale(self.background_image, (SCREEN_WIDTH, SCREEN_HEIGHT))
        self.screen = screen
        self.obstacles = Obstacle(screen)
        self.monsters = [Monster("beast", 1, "beast",(0,5), "olej_vs_bestia", screen),
            Monster("cursed", 2, "cursed",(10,5), "olej_vs_przeklety", screen),
            Monster("draconid", 3, "draconid", (16,11), "olej_vs_drakonid", screen),
            ]
        self.witcher = Witcher(screen, self, self.obstacles.obstacles_coordinates)
    

    def draw(self, screen):
        screen.blit(self.background_image, (0, 0))
        # Rysuj przeszkody
        self.obstacles.draw_obstacles()

        for monster in self.monsters:
            monster.draw_monster()

        
   
        # Rysuj cel bfsa
        pygame.draw.rect(self.screen, GREEN, (BFS_GOAL_X * SQUARE_SIDE, BFS_GOAL_Y * SQUARE_SIDE, SQUARE_SIDE, SQUARE_SIDE))

        # Rysuj siatkę
        for x in range(0, SCREEN_WIDTH, SQUARE_SIDE):
            pygame.draw.line(screen, BLACK, (x, 0), (x, SCREEN_HEIGHT), 2)
        for y in range(0, SCREEN_HEIGHT, SQUARE_SIDE):
            pygame.draw.line(screen, BLACK, (0, y), (SCREEN_WIDTH, y), 2)

    def spawn_monster(self):
            if all(monster.level > self.witcher.level for monster in self.monsters):
                new_monster = Monster("beast", random.randint(1, self.witcher.level), "beast", (random.randint(0, GSIZE_W - 1), random.randint(0, GSIZE_H - 1)), "olej_vs_bestia", self.screen)
            else:
                new_monster = Monster("beast", random.randint(1, 10), "beast", (random.randint(0, GSIZE_W - 1), random.randint(0, GSIZE_H - 1)), "olej_vs_bestia", self.screen)

            print(new_monster.monster_coordinates)
            while new_monster.monster_coordinates in self.obstacles.obstacles_coordinates:
                new_monster.monster_coordinates = (random.randint(0, GSIZE_W - 1), random.randint(0, GSIZE_H - 1))

            self.monsters.append(new_monster) 
            print(new_monster.level)
            print(new_monster.monster_coordinates)
             
        
        
        