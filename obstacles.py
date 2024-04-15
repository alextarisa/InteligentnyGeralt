import pygame
from bfs import obstacles_bfs

class Obstacle(pygame.sprite.Sprite):
    def __init__(self, x, y, width, height):
        super().__init__()
        self.image = pygame.Surface((width, height))  # Tworzenie powierzchni przeszkody
        self.image.fill((255, 0, 0))  # Kolor czerwony dla przeszkody (możesz zmienić na inny)
        self.rect = self.image.get_rect(topleft=(x, y))  # Ustawienie pozycji przeszkody

def create_obstacles(field):
    # Funkcja dodająca przeszkodę
    def add_obstacle(x_start, x_end, y_start, y_end):
        for x in range(x_start, x_end, 50):
            for y in range(y_start, y_end, 50):
                field.add_obstacle(x, y, 50, 50)

    #bfs
    for i in obstacles_bfs:
        add_obstacle(i.x, i.x+50, i.y, i.y+50)
        
    # Dodawanie przeszkód zgodnie z podanymi wymiarami
    add_obstacle(0, 200, 0, 50)
    add_obstacle(0, 200, 50, 100)
    add_obstacle(100, 200, 100, 150)
    add_obstacle(0, 100, 350, 500)
    add_obstacle(50, 150, 650, 750)
    add_obstacle(0, 50, 700, 850)
    add_obstacle(300, 450, 50, 150)
    add_obstacle(600, 1000, 0, 100)
    add_obstacle(850, 950, 100, 150)
    add_obstacle(800, 950, 150, 200)
    add_obstacle(750, 900, 200, 250)
    add_obstacle(700, 850, 250, 300)
    add_obstacle(650, 850, 300, 350)
    add_obstacle(650, 950, 350, 400)
    add_obstacle(700, 950, 400, 500)
    add_obstacle(750, 1000, 500, 550)
    add_obstacle(850, 1000, 600, 650)
    add_obstacle(750, 800, 600, 650)
    add_obstacle(700, 950, 650, 700)
    add_obstacle(750, 900, 700, 750)
    add_obstacle(700, 850, 750, 850)
    add_obstacle(1150, 1300, 0, 50)
    add_obstacle(1250, 1300, 50, 100)
    add_obstacle(1500, 1700, 0, 100)
    add_obstacle(1550, 1600, 350, 400)
    add_obstacle(1550, 1700, 400, 850)
    add_obstacle(1450, 1550, 400, 450)
    add_obstacle(1450, 1500, 450, 500)
    add_obstacle(1500, 1550, 650, 800)
