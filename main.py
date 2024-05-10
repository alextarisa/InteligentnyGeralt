import pygame
import random
from pygame.locals import QUIT, K_ESCAPE
from witcher import Witcher
from field import Field 
from constants import SCREEN_WIDTH, SCREEN_HEIGHT



RUNNING = True

pygame.init()
pygame.display.set_caption("The Witcher")
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
field = Field(screen)
obstacles = field.obstacles.obstacles_coordinates
witcher = Witcher(screen, field, obstacles)
monsters = field.monsters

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

    for monster in monsters:
        if witcher.rect.colliderect(monster.rect):
        # Collision detected, remove the monster
            if witcher.level >= monster.level:   
                monsters.remove(monster)
                witcher.level += 1
                for i in range (random.randint(1,5)):
                    field.spawn_monster()
            else: 
                print("You lost")

    
    
    field.draw(screen)
    screen.blit(witcher.image, witcher.rect)
    pygame.display.flip()
    clock.tick(30) # 0.5 sek

pygame.quit()


