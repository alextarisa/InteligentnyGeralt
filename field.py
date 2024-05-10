import pygame
import random
from constants import GSIZE_H, GSIZE_W, SQUARE_SIDE, SCREEN_WIDTH, SCREEN_HEIGHT, BLACK, GREEN, BFS_GOAL_X, BFS_GOAL_Y
from obstacles import Obstacle
from halfObstacles import HalfObstacles
from monster import Monster
from witcher import Witcher

class Field():
    def __init__(self, screen):
        self.background_image = pygame.image.load("Img/Witcher/mapa.png")
        self.background_image = pygame.transform.scale(self.background_image, (SCREEN_WIDTH, SCREEN_HEIGHT))
        self.screen = screen
        self.obstacles = Obstacle(screen)
        self.halfObstacles = HalfObstacles(screen)
        self.monsters = [Monster("bear", 1, "beast",(0,5), "olej_vs_bestia", screen),
            Monster("wolf", 2, "beast",(20,2), "olej_vs_bestia", screen),
            Monster("boar", 3, "beast", (16,11), "olej_vs_bestia", screen),
            ]
        self.witcher = Witcher(screen, self, self.obstacles.obstacles_coordinates)
    

    def draw(self, screen):
        screen.blit(self.background_image, (0, 0))
        # Rysuj przeszkody
        self.obstacles.draw_obstacles()
        self.halfObstacles.draw_halfObstacles_river()
        self.halfObstacles.draw_halfObstacles_bush()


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
        if (len(self.monsters) >= ((GSIZE_W * GSIZE_H) - len(self.obstacles.obstacles_coordinates)) / 2):
            return 
        else:
            # Determine the level of the new monster based on the witcher's level
            if all(monster.level > self.witcher.level for monster in self.monsters):
                level = random.randint(1, self.witcher.level)
            else:
                level = random.randint(1, self.witcher.level + 10)

            # Generate random coordinates for the new monster
            coordinates = (random.randint(0, GSIZE_W - 1), random.randint(0, GSIZE_H - 1))
            print(coordinates)
            # Ensure the new monster does not spawn on an obstacle
            while coordinates in self.obstacles.obstacles_coordinates or any(monster.monster_coordinates == coordinates for monster in self.monsters):
                coordinates = (random.randint(0, GSIZE_W - 1), random.randint(0, GSIZE_H - 1))

            # Randomly select a monster type from the list
            selected_monster_type = random.choice(Monster.monster_types(level, coordinates, self.screen))

            # Create a new monster instance with the selected type, level, and coordinates
            new_monster = Monster(selected_monster_type.name, level, selected_monster_type.type, coordinates, selected_monster_type.susceptibility, self.screen)

            # Add the new monster to the list of monsters
            self.monsters.append(new_monster)

            print(new_monster.level)
            print(new_monster.monster_coordinates)
                
            
            
            

            