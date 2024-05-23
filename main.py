import pygame
import random
from pygame.locals import QUIT, K_ESCAPE
from witcher import Witcher
from field import Field 
from monster import Monster
from constants import SCREEN_WIDTH, SCREEN_HEIGHT, BFS_GOAL_X, BFS_GOAL_Y 



RUNNING = True
HUNTING = False

pygame.init()
pygame.display.set_caption("The Witcher")
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
field = Field(screen)
obstacles = field.obstacles.obstacles_coordinates + field.halfObstacles.halfObstacles_river_coordinates # bfs nie moze przechodzic przez przeszkody i przez rzeke
witcher = Witcher(screen, field, obstacles)
monsters = Monster.listof_monsters(screen)
killing = False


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
                witcher.initiate_bfs(BFS_GOAL_X, BFS_GOAL_Y)
            elif event.key == pygame.K_q: # Q = A*
                witcher.initiate_a_star(BFS_GOAL_X, BFS_GOAL_Y)
            elif event.key == pygame.K_m:  # M = search for closest monster
                HUNTING = not HUNTING
            elif event.key == pygame.K_k:  # K = decision tree A* monster killing
                killing = not killing
            elif witcher.health <= 0:
                print("The witcher died. Game ends")
                RUNNING = False
                
    witcher.fight_monsters(monsters,killing,screen)
    
    field.draw(screen, monsters)
    screen.blit(witcher.image, witcher.rect)
    pygame.display.flip()
    clock.tick(30) # 0.5 sek

    if HUNTING:
        closest_monster = witcher.find_closest_monster(monsters)

    if killing:
        closest_monster = witcher.a_star_monsters(monsters, screen)

pygame.quit()


