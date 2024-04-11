import pygame
from pygame.locals import QUIT
from witcher import Witcher
from field import Field 
from constants import SCREEN_WIDTH, SCREEN_HEIGHT


# Constants
RUNNING = True


pygame.init()
pygame.display.set_caption("The Witcher")
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
field = Field()
obstacles = field.obstacles
witcher = Witcher(obstacles)
clock = pygame.time.Clock()

while RUNNING:
    for event in pygame.event.get():
        if event.type == QUIT:
            RUNNING = False
        elif event.type == pygame.KEYDOWN:
            witcher.move(event)

    field.draw(screen)
    screen.blit(witcher.witcher_image_right, witcher.rect)
    pygame.display.flip()
    clock.tick(30)

pygame.quit()


from cursed import Cursed
from beast import Beast

cursed1 = Cursed("wilkolak")
beast1 = Beast("dzik")

print(cursed1.name, cursed1.susceptibility)
print(beast1.name, beast1.susceptibility)

