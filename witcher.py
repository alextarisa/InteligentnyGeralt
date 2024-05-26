import warnings
warnings.filterwarnings("ignore", category=DeprecationWarning)
import os
os.environ['TF_ENABLE_ONEDNN_OPTS'] = '0'
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '2'
import tensorflow as tf
import cv2
import numpy as np
from tensorflow.keras.models import load_model
import pygame
import math
from pygame.locals import K_LEFT, K_RIGHT, K_UP, K_DOWN, K_a, K_d, K_w, K_s
from constants import SQUARE_SIDE, GSIZE_H, GSIZE_W,KOSZT_KRZAKI,KOSZT_RZEKA,KOSZT_ZWYKLEPOLE
import bfs
import a_star
from collections import deque
import halfObstacles
import pandas as pd
import random
from enemy import Enemy

class Witcher():
    def __init__(self, screen, field, obstacles_coordinates):
        super(Witcher, self).__init__()
        self.obstacles_coordinates = obstacles_coordinates
        self.screen = screen
        self.model = load_model(os.path.join('model', 'human_or_bear_model.h5'))
        self.field = field
        self.witcher_image_left = pygame.image.load("Img/Witcher/geralt_left.png").convert_alpha()
        self.witcher_image_right = pygame.image.load("Img/Witcher/geralt_right.png").convert_alpha()
        self.witcher_image_up = pygame.image.load("Img/Witcher/geralt_up.png").convert_alpha()
        self.witcher_image_down = pygame.image.load("Img/Witcher/geralt_down.png").convert_alpha()
        self.witcher_image_left = pygame.transform.scale(self.witcher_image_left, (SQUARE_SIDE, SQUARE_SIDE))
        self.witcher_image_right = pygame.transform.scale(self.witcher_image_right, (SQUARE_SIDE, SQUARE_SIDE))
        self.witcher_image_up = pygame.transform.scale(self.witcher_image_up, (SQUARE_SIDE, SQUARE_SIDE))
        self.witcher_image_down = pygame.transform.scale(self.witcher_image_down, (SQUARE_SIDE, SQUARE_SIDE))   
        # Wspolrzedne wiedzmina w momencie zrespienia (0,100):
        self.x = 0
        self.y = 2
        self.rect = self.witcher_image_right.get_rect(topleft=(self.x * SQUARE_SIDE, self.y * SQUARE_SIDE))
        self.directions = ['up', 'left', 'down', 'right']
        self.direction = "right"
        self.image = self.witcher_image_right


    def update_image(self):
        if self.direction == "left":
            self.image = self.witcher_image_left
        elif self.direction == "right":
            self.image = self.witcher_image_right
        elif self.direction == "up":
            self.image = self.witcher_image_up
        elif self.direction == "down":
            self.image = self.witcher_image_down


    def move(self, event):
        new_x = self.x
        new_y = self.y
        
        if event.key == K_LEFT or event.key == K_a:
            new_x -= 1
            self.direction = "left"
        elif event.key == K_RIGHT or event.key == K_d:
            new_x += 1
            self.direction = "right"
        elif event.key == K_UP or event.key == K_w:
            new_y -= 1
            self.direction = "up"
        elif event.key == K_DOWN or event.key == K_s:
            new_y += 1
            self.direction = "down"
     
        # Jesli nie ma kolizji to zaktualizuj pozycje
        if self.can_move(new_x, new_y):
            self.rect.move_ip((new_x - self.x) * SQUARE_SIDE, (new_y - self.y) * SQUARE_SIDE)
            self.x = new_x
            self.y = new_y

        self.update_image()


    def can_move(self, witcherX, witcherY):
        # Czy nowa pozycja miesci sie w granicach planszy
        if not (0 <= witcherX < GSIZE_W and 0 <= witcherY < GSIZE_H):
            return False     
         
        # Czy nowa pozycja nie wchodzi na przeszkode
        for obstacle in self.obstacles_coordinates:
            obstacleX, obstacleY = obstacle
            if witcherX == obstacleX and witcherY == obstacleY:
                return False
        return True

    def move_bfs(self, actions):
        self.direction_index = self.directions.index(self.direction)
        for action in actions:
            new_x = self.x
            new_y = self.y
            if action == 'forward':
                if self.directions[self.direction_index] == 'up':
                    new_y -= 1
                elif self.directions[self.direction_index] == 'down':
                    new_y += 1
                elif self.directions[self.direction_index] == 'left':
                    new_x -= 1
                elif self.directions[self.direction_index] == 'right':
                    new_x += 1
            elif action == 'left':
                self.direction_index = (self.direction_index + 1) % 4
                self.direction = self.directions[self.direction_index]
            elif action == 'right':
                self.direction_index = (self.direction_index - 1) % 4
                self.direction = self.directions[self.direction_index]

            # ruch na ekranie
            self.update_image()
            self.rect.move_ip((new_x - self.x) * SQUARE_SIDE, (new_y - self.y) * SQUARE_SIDE)
            self.x = new_x
            self.y = new_y
            self.field.draw(self.screen)
            self.screen.blit(self.image, self.rect)
            pygame.display.flip()
            pygame.time.delay(500)  # 0.5 sekundy
  

    def initiate_bfs(self): 
        # goal test pozostal w pliku bfs      
        fringe = deque()
        explored = []
        istate = bfs.State(self.x, self.y, self.direction)      
        actions = bfs.graph_search(fringe, explored, istate, self.obstacles_coordinates)
        if actions:
            self.move_bfs(actions)
        print("BFS:", actions)

    def initiate_a_star(self):
        # goal test pozostal w pliku bfs
        istate = a_star.State(self.x, self.y, self.direction)
        actions = a_star.graph_search(istate, self.obstacles_coordinates)
        if actions:
            self.move_bfs(actions)
        print("A_star:", actions)

    def initiate_NN(self, enemies):
        for enemy in enemies[:]:  # Copy the list to avoid modification during iteration
            # Get the enemy's coordinates
            goal_x, goal_y = enemy.enemy_coordinates

            # Initialize the starting state
            istate = a_star.State(self.x, self.y, self.direction)

            # Perform the A* search to get actions
            actions = a_star.graph_search(istate, self.obstacles_coordinates, goal_x, goal_y)

            if actions:
                self.move_bfs(actions)
                print(f"Moved to enemy {enemy.name} at {enemy.enemy_coordinates}")
                
                # Load and preprocess the enemy image
                img_path = os.path.join("NN_test", f"{enemy.name}.png")
                img = cv2.imread(img_path)
                resize = tf.image.resize(img, (256, 256))
                yhat = self.model.predict(np.expand_dims(resize / 255.0, 0))

                if yhat > 0.5: 
                    print('Predicted class is Human')
                    print('Stay safe my friend.')
                else:
                    print('Predicted class is a Bear')
                    print('Bear has been killed.')
                    enemies.remove(enemy)
                

        print("All entities have been approached.")


