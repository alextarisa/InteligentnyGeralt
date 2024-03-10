import pygame
from constants import GSIZE, WIDTH, HEIGHT, MARGIN, SCREEN_WIDTH, SCREEN_HEIGHT, DBROWN, BROWN


class Field(pygame.sprite.Sprite):
    def __init__(self):
        super(Field, self).__init__()
        self.surf = pygame.Surface((WIDTH, HEIGHT))
        self.surf.fill(BROWN)

    def draw(self, screen):
        screen.fill(DBROWN)
        for row in range(GSIZE):
            for column in range(GSIZE):
                field_rect = self.surf.get_rect(topleft=((MARGIN + WIDTH) * row + MARGIN, (MARGIN + HEIGHT) * column + MARGIN))
                screen.blit(self.surf, field_rect)



        