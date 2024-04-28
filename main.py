import pygame
from pygame.locals import QUIT, K_ESCAPE
from witcher import Witcher
from field import Field 
from constants import SCREEN_WIDTH, SCREEN_HEIGHT



RUNNING = True

pygame.init()
pygame.display.set_caption("The Witcher")
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
field = Field(screen)
obstacles = field.obstacles.obstacles_coordinates #+ field.halfObstacles.halfObstacles_river_coordinates # bfs nie moze przechodzic przez przeszkody i przez rzeke
#obstaclesA = field.obstacles.obstacles_coordinates # bfs nie moze przechodzic przez przeszkody i przez rzeke
#halfObstacelsA = field.halfObstacles
witcher = Witcher(screen, field, obstacles)


clock = pygame.time.Clock()
while RUNNING:
    for event in pygame.event.get():
        if event.type == QUIT:
            RUNNING = False
        elif event.type == pygame.KEYDOWN:
            witcher.move(event)
            if event.key == K_ESCAPE:  # Esc = quit
                RUNNING = False              
            elif event.key == pygame.K_b: # B = bfs
                witcher.initiate_bfs()
            elif event.key == pygame.K_a: # A = A*
                witcher.initiate_a_star()
    
    
    field.draw(screen)
    screen.blit(witcher.image, witcher.rect)
    pygame.display.flip()
    clock.tick(30) # 0.5 sek

pygame.quit()


