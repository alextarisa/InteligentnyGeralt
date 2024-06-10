import pygame
from pygame.locals import QUIT, K_ESCAPE
from witcher import Witcher
from field import Field 
from monster import Monster
from npc import Npc
from constants import SCREEN_WIDTH, SCREEN_HEIGHT, BFS_GOAL_X, BFS_GOAL_Y 



RUNNING = True
pygame.init()
pygame.display.set_caption("The Witcher")
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
field = Field(screen)
obstacles = field.obstacles.obstacles_coordinates
npcs = Npc.listof_npcs(screen)
monsters = Monster.initaial_monster_list(screen)
witcher = Witcher(screen, field, obstacles, npcs)
killing = [False]
spawning_monsters = [True]
print("Poziom Geralta: ", witcher.level)
print("Zdrowie Geralta: ", witcher.health)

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
                witcher.initiate_bfs(BFS_GOAL_X, BFS_GOAL_Y, monsters)
            elif event.key == pygame.K_q: # Q = A*
                witcher.initiate_a_star(BFS_GOAL_X, BFS_GOAL_Y, monsters)
            elif event.key == pygame.K_k:  # K = decision tree A* monster killing
                killing[0] = not killing[0]
            elif witcher.health <= 0:
                print("The witcher died. Game ends")
                RUNNING = False
            elif event.key == pygame.K_m:  # M = monster spawning
                for i in range (3):
                    Monster.spawn_monster(monsters, witcher.level, screen, npcs)
                  
    if killing[0]:
        closest_monster = witcher.a_star_monsters(monsters, npcs, screen, killing)
    witcher.fight_monsters(monsters, npcs, killing, screen, spawning_monsters)


    field.draw(screen, monsters, npcs)
    screen.blit(witcher.image, witcher.rect)
    pygame.display.flip()
    clock.tick(30) # 0.5 sek

    

pygame.quit()


