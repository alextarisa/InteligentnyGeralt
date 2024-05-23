import pygame
from constants import SQUARE_SIDE, SCREEN_WIDTH, SCREEN_HEIGHT, BLACK, GREEN, BFS_GOAL_X, BFS_GOAL_Y
from obstacles import Obstacle
from halfObstacles import HalfObstacles
<<<<<<< HEAD
=======
from witcher import Witcher
from monster import Monster
>>>>>>> origin/Pawel

class Field():
    def __init__(self, screen):
        self.background_image = pygame.image.load("Img/Witcher/mapa.png")
        self.background_image = pygame.transform.scale(self.background_image, (SCREEN_WIDTH, SCREEN_HEIGHT))
        self.screen = screen
        self.obstacles = Obstacle(screen)
        self.halfObstacles = HalfObstacles(screen)
<<<<<<< HEAD
=======
        self.witcher = Witcher(screen, self, self.obstacles.obstacles_coordinates)
>>>>>>> origin/Pawel
    

    def draw(self, screen, monsters):
        screen.blit(self.background_image, (0, 0))
        # Rysuj przeszkody
<<<<<<< HEAD
        self.obstacles.draw_obstacles()
        self.halfObstacles.draw_halfObstacles_river()
        self.halfObstacles.draw_halfObstacles_bush()

=======
>>>>>>> origin/Pawel
        # Rysuj cel bfsa
        pygame.draw.rect(self.screen, GREEN, (BFS_GOAL_X * SQUARE_SIDE, BFS_GOAL_Y * SQUARE_SIDE, SQUARE_SIDE, SQUARE_SIDE))

        self.obstacles.draw_obstacles()
        self.halfObstacles.draw_halfObstacles_river()
        self.halfObstacles.draw_halfObstacles_bush()


        for monster in monsters:
            monster.draw_monster()

        
   
        
        # Rysuj siatkę
        for x in range(0, SCREEN_WIDTH, SQUARE_SIDE):
            pygame.draw.line(screen, BLACK, (x, 0), (x, SCREEN_HEIGHT), 2)
        for y in range(0, SCREEN_HEIGHT, SQUARE_SIDE):
            pygame.draw.line(screen, BLACK, (0, y), (SCREEN_WIDTH, y), 2)

    
                
            
            
            

            