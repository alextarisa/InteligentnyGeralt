import pygame
import math
from pygame.locals import K_LEFT, K_RIGHT, K_UP, K_DOWN, K_a, K_d, K_w, K_s
from constants import SQUARE_SIDE, GSIZE_H, GSIZE_W, MAX_HEALTH,KOSZT_KRZAKI,KOSZT_RZEKA,KOSZT_ZWYKLEPOLE, MAX_MONSTERS, MAX_LEVEL, MAX_OILS
import monster
import bfs
import a_star
from collections import deque
import halfObstacles
import pandas as pd
import decision_tree
import random
from pygame.locals import QUIT, K_ESCAPE
from prediction import Prediction


class Witcher():

    def __init__(self, screen, field, obstacles_coordinates, npcs):
        super(Witcher, self).__init__()
        self.obstacles_coordinates = obstacles_coordinates
        self.screen = screen
        self.field = field
        self.npcs = npcs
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
        self.level = 1
        self.health = MAX_HEALTH
        self.oils = MAX_OILS.copy()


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


    def move_bfs(self, actions, monsters, running):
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
            self.field.draw(self.screen, monsters, self.npcs)
            for npc in self.npcs: npc.met = False
            self.screen.blit(self.image, self.rect)
            pygame.display.flip()
            
            # okno gry nie zawiesza sie
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    exit()
                elif event.type == pygame.KEYDOWN:
                    if event.key == K_ESCAPE:
                        pygame.quit()
                        exit()
                    if event.key == pygame.K_SPACE: # spacja = przerwanie ruchu
                        running[0] = False
                        return

            pygame.time.delay(100) # szybkosc ruchu wiedzmina
  

    def initiate_bfs(self, goal_x, goal_y, monsters):      
        fringe = deque()
        explored = []
        istate = bfs.State(self.x, self.y, self.direction)      
        actions = bfs.graph_search(fringe, explored, istate, self.obstacles_coordinates, goal_x, goal_y)
        if actions:
            print("BFS:", actions)
            self.move_bfs(actions, monsters, [True])
        

        
    def initiate_a_star(self, goal_x, goal_y, monsters):
        istate = a_star.State(self.x, self.y, self.direction)
        actions = a_star.graph_search(istate, self.obstacles_coordinates, goal_x, goal_y)
        if actions:
            print("A_star:", actions)
            self.move_bfs(actions, monsters, [True])
        


    def a_star_monsters(self, monsters, npcs, screen, killing):
        data = pd.read_csv('witcher_data.csv')

            # Drop the 'oils' column
        data.drop('oils', axis=1, inplace=True)

        valid_monsters = [(monster, abs(monster.monster_coordinates[0] - self.x) + abs(monster.monster_coordinates[1] - self.y)) for monster in monsters]

        # Sort by distance
        valid_monsters.sort(key=lambda x: x[1])

        target_monster = None  # Initialize target monster variable

        #for monster, distance in valid_monsters:
         #   target_monster = monster

        for monster, distance in valid_monsters:
            cost = KOSZT_ZWYKLEPOLE
            ho = halfObstacles.HalfObstacles(screen)
            if (monster.monster_coordinates in ho.river_coordinates()):
                cost = KOSZT_RZEKA
            elif (monster.monster_coordinates in ho.bush_coordinates()):
                cost = KOSZT_KRZAKI
            input_data = pd.DataFrame({
                'witcher_health': [self.health],
                'witcher_level': [self.level],
                'field_cost': [cost],
                'SLC': [distance],  # Use distance instead of calculating it again
                'monster_class_' + monster.type: [1],
                'monster_level': [monster.level],
                'monster_susceptibility_' + monster.susceptibility: [1]
            })
            # Uncomment this to print the input data, it allows to see what the witcher picks to fight better
            # print(input_data)

            decision_tree.preprocess_input(input_data,monster.type,data)
            prediction = decision_tree.predict_attack(input_data)
            if prediction == True:
                target_monster = monster 
                break # Assign the monster if prediction is to attack

        if target_monster:
            # Create a goal state representing the position of the target monster
            # goal_state = a_star.State(target_monster.monster_coordinates[0], target_monster.monster_coordinates[1], None)
            dangers = []
            for monster, d in valid_monsters:
                if monster != target_monster:
                    dangers.append(monster.monster_coordinates)

            # Use A* to find the optimal path to the target monster
            actions = a_star.graph_search(a_star.State(self.x, self.y, self.direction), dangers + self.obstacles_coordinates, target_monster.monster_coordinates[0], target_monster.monster_coordinates[1])
            #print("A_star:", actions)

            if actions:
                # Move the Witcher along the A* route
                self.move_bfs(actions,monsters, killing)
            else:
                print("\nA_star: No path found")
        else:
            print("\nGeralt idzie się uleczyć przed następną walką")
            goal_npc = None
            min_distance = float('inf')

            for npc in npcs:
                if not npc.met:
                    distance = abs(npc.npc_coordinates[0] - self.x) + abs(npc.npc_coordinates[1] - self.y)
                    if distance < min_distance:
                        min_distance = distance
                        goal_npc = npc

            if goal_npc:
                actions = a_star.graph_search(a_star.State(self.x, self.y, self.direction), self.obstacles_coordinates, goal_npc.npc_coordinates[0], goal_npc.npc_coordinates[1])
                if actions:
                    self.move_bfs(actions, monsters, killing)
            else:
                print("No NPCs found for healing")


    def fight_monsters(self, monsters, npcs, kill, screen, spawning_monsters):
        for m in monsters:
            if self.rect.colliderect(m.rect):
                # Collision detected, predict monster class and remove the monster
                print()
                predictor = Prediction()
                predicted_class = predictor.predict(f'NN_test/{m.name}.png')
                print(f"Predicted class is {predicted_class}")

                if self.level >= m.level: 
                    if(self.level > m.level + 1):
                        self.oils = MAX_OILS
                        if(m.susceptibility in self.oils):
                            self.oils.remove(m.susceptibility)
                            self.health += 10
                        else:
                            self.health += 5
                        if self.health > MAX_HEALTH:
                            self.health = MAX_HEALTH
                    else:
                        if(m.susceptibility in self.oils):
                            self.oils.remove(m.susceptibility)
                        else:
                            self.health -= 10  
                        if(self.level < MAX_LEVEL):
                            self.level += 1

                    monsters.remove(m)

                elif(self.level + 2 >= m.level):
                    if(m.susceptibility in self.oils):
                        self.health -= 15  
                        self.oils.remove(m.susceptibility)
                    else:
                        self.health -= 20  
                    if(self.level < MAX_LEVEL):
                        self.level += 1
                    monsters.remove(m)
                                    
                else: 
                    if(m.susceptibility in self.oils):
                        self.health -= 20  
                        self.oils.remove(m.susceptibility)
                    else:
                        self.health -= 25  
                    if(self.level < MAX_LEVEL):
                        self.level += 1
                    monsters.remove(m)

                if spawning_monsters[0]:
                    for i in range (random.randint(1,3)):            
                        monster.Monster.spawn_monster(monsters, self.level, screen, npcs)

                if len(monsters) >= MAX_MONSTERS:
                    spawning_monsters[0] = False 
                elif len(monsters) == 0:
                    kill[0] = False
                    print ("\nYou won. Geralt killed all monsters.")

                print("Poziom Geralta: ", self.level)
                print("Zdrowie Geralta: ", self.health)
                return
                     
        for npc in npcs:
            if self.rect.colliderect(npc.rect) and not npc.met:
                # npc leczy
                self.health += 10
                if self.health > MAX_HEALTH:
                    self.health = MAX_HEALTH
                
                # npc daje oleje
                self.oils = MAX_OILS

                print("\nEnjoy this little gift. Stay safe my friend")
                print("Zdrowie Geralta po uleczeniu: ", self.health)
                npc.met = True
                return




