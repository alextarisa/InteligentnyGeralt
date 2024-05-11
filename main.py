import pygame
import random
from pygame.locals import QUIT, K_ESCAPE
from witcher import Witcher
from field import Field 
from constants import SCREEN_WIDTH, SCREEN_HEIGHT, MAX_HEALTH, MAX_OILS, BFS_GOAL_X, BFS_GOAL_Y 



RUNNING = True
HUNTING = False
KILLING = False
SPAWNING = True

pygame.init()
pygame.display.set_caption("The Witcher")
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
field = Field(screen)
obstacles = field.obstacles.obstacles_coordinates
witcher = Witcher(screen, field, obstacles)
monsters = field.monsters
target = (20,2)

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
                KILLING = not KILLING
            elif witcher.health <= 0:
                print("The witcher died. Game ends")
                RUNNING = False
                

    if HUNTING:
        closest_monster = witcher.find_closest_monster(field.monsters)

    if KILLING:
        closest_monster = witcher.a_star_monsters(field.monsters, screen)

    for monster in monsters:
        if witcher.rect.colliderect(monster.rect):
        # Collision detected, remove the monster
            if witcher.level >= monster.level: 
                if(witcher.level > monster.level + 1):
                    witcher.oils = MAX_OILS
                    if(monster.susceptibility in witcher.oils):
                        witcher.oils.remove(monster.susceptibility)
                        witcher.health += 10
                    else:
                        witcher.health += 5
                    if witcher.health > MAX_HEALTH:
                        witcher.health = MAX_HEALTH
                else:
                    if(monster.susceptibility in witcher.oils):
                        witcher.oils.remove(monster.susceptibility)
                    else:
                        witcher.health -= 5 
                    if(witcher.level < 10):
                        witcher.level += 1

                monsters.remove(monster)
                for i in range (random.randint(1,3)):
                    field.spawn_monster(SPAWNING)

                if len(monsters) == 20:
                    SPAWNING = False   

                if len(monsters) == 0:
                    KILLING = False
                    print ("You won. Geralt killed all monsters.")  

                print("Oils: ", witcher.oils)
                print("Health:", witcher.health)
            elif(witcher.level + 2 >= monster.level):
                if(monster.susceptibility in witcher.oils):
                    witcher.health -= 10
                    witcher.oils.remove(monster.susceptibility)
                else:
                    witcher.health -= 20

                witcher.level += 1
                monsters.remove(monster)
                for i in range (random.randint(1,3)):
                    field.spawn_monster(SPAWNING)
                if len(monsters) == 20:
                    SPAWNING = False   

                if len(monsters) == 0:
                    KILLING = False
                    print ("You won. Geralt killed all monsters.")  

                print("Oils: ", witcher.oils)
                print("Health:", witcher.health)
            else: 
                RUNNING = False
                print("You lost")

    
    
    field.draw(screen)
    screen.blit(witcher.image, witcher.rect)
    pygame.display.flip()
    clock.tick(30) # 0.5 sek

pygame.quit()


