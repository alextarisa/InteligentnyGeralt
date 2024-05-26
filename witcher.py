import pygame
import math
from pygame.locals import K_LEFT, K_RIGHT, K_UP, K_DOWN, K_a, K_d, K_w, K_s
from constants import SQUARE_SIDE, GSIZE_H, GSIZE_W, MAX_HEALTH,KOSZT_KRZAKI,KOSZT_RZEKA,KOSZT_ZWYKLEPOLE
import monster
import bfs
import a_star
from collections import deque
from oil import MAX_OILS
import halfObstacles
import pandas as pd
import decision_tree
import random



class Witcher():

    def __init__(self, screen, field, obstacles_coordinates):
        super(Witcher, self).__init__()
        self.obstacles_coordinates = obstacles_coordinates
        self.screen = screen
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
        self.level = 1
        self.health = MAX_HEALTH
        self.oils = MAX_OILS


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


    def move_bfs(self, actions, monsters):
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
            self.field.draw(self.screen, monsters)
            self.screen.blit(self.image, self.rect)
            pygame.display.flip()
            pygame.time.delay(100)  # 0.5 sekundy
  

    def initiate_bfs(self, x, y): 
        # goal test pozostal w pliku bfs      
        fringe = deque()
        explored = []
        istate = bfs.State(self.x, self.y, self.direction)      
        actions = bfs.graph_search(fringe, explored, istate, self.obstacles_coordinates, x, y)
        if actions:
            self.move_bfs(actions)
        print("BFS:", actions)

    
    def find_closest_monster(self, monsters):
        # Filter monsters by level and calculate distances
        valid_monsters = [(monster, math.sqrt((monster.monster_coordinates[0] - self.x)**2 + (monster.monster_coordinates[1] - self.y)**2)) for monster in monsters if monster.level <= self.level + 2]

        # Sort by distance
        valid_monsters.sort(key=lambda x: x[1])

        if valid_monsters:
            # Get the closest monster
            closest_monster, distance = valid_monsters[0]

            # Set BFS goal to the position of the closest monster
            bfs_goal_x, bfs_goal_y = closest_monster.monster_coordinates

            # Calculate BFS route to the closest monster
            fringe = deque()
            explored = []
            istate = bfs.State(self.x, self.y, self.direction)      
            actions = bfs.graph_search(fringe, explored, istate, self.obstacles_coordinates, bfs_goal_x, bfs_goal_y)
            if actions:
                # Move Witcher along the BFS route
                self.move_bfs(actions)

            return closest_monster

        else:
            print("No valid monsters found.")
            return None
        
    def initiate_a_star(self, goal_x, goal_y):
        fringe = []
        explored = []
        # goal test pozostal w pliku bfs
        istate = a_star.State(self.x, self.y, self.direction)
        actions = a_star.graph_search(fringe, explored, istate, self.obstacles_coordinates, goal_x, goal_y)
        if actions:
            self.move_bfs(actions)
        print("A_star:", actions)

    def a_star_monsters(self, monsters, screen):
        data = pd.read_csv('witcher_data.csv')

            # Drop the 'oils' column
        data.drop('oils', axis=1, inplace=True)

        valid_monsters = [(monster, math.sqrt((monster.monster_coordinates[0] - self.x)**2 + (monster.monster_coordinates[1] - self.y)**2)) for monster in monsters]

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
            #print(input_data)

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
            #print(target_monster)
            # Use A* to find the optimal path to the target monster
            fringe_mon=[]
            explored_mon=[]
            actions = a_star.graph_search(fringe_mon,explored_mon,a_star.State(self.x, self.y, self.direction), dangers + self.obstacles_coordinates, target_monster.monster_coordinates[0], target_monster.monster_coordinates[1])

            if actions:
                # Move the Witcher along the A* route
                self.move_bfs(actions,monsters)

            print("A_star:", actions)
        else:
            print("No monsters to attack.")


    def fight_monsters(witcher, monsters, kill, screen): #dodaj konkretnego monstera ! 
        for m in monsters:
            if witcher.rect.colliderect(m.rect):
            # Collision detected, remove the monster
                if witcher.level >= m.level: 
                    if(witcher.level > m.level + 1):
                        witcher.oils = MAX_OILS
                        if(m.susceptibility in witcher.oils):
                            witcher.oils.remove(m.susceptibility)
                            witcher.health += 10
                        else:
                            witcher.health += 5
                        if witcher.health > MAX_HEALTH:
                            witcher.health = MAX_HEALTH
                    else:
                        if(m.susceptibility in witcher.oils):
                            witcher.oils.remove(m.susceptibility)
                        else:
                            witcher.health -= 5 
                        if(witcher.level < 10):
                            witcher.level += 1

                    monsters.remove(m)
                    for i in range (random.randint(1,3)):
                        monster.Monster.spawn_monster(monsters, witcher.level, screen)

                    if len(monsters) == 6:
                        spawning = False   
                    

                    if len(monsters) == 0:
                        kill = False
                        print ("You won. Geralt killed all monsters.")  

                    print("Poziom Geralta: ", witcher.level)
                    print("Zdrowie Geralta: ", witcher.health)

                    #print("Oils: ", witcher.oils)
                    #print("Health:", witcher.health)
                elif(witcher.level + 2 >= m.level):
                    if(m.susceptibility in witcher.oils):
                        witcher.health -= 10
                        witcher.oils.remove(m.susceptibility)
                    else:
                        witcher.health -= 20
                    if(witcher.level < 10):
                        witcher.level += 1
                    monsters.remove(m)
                    for i in range (random.randint(1,3)):
                        monster.Monster.spawn_monster(monsters, witcher.level, screen)
                    if len(monsters) == 6:
                        spawning = False   

                    if len(monsters) == 0:
                        kill = False
                        print ("You won. Geralt killed all monsters.")  

                    print("Poziom Geralta: ", witcher.level)
                    print("Zdrowie Geralta: ", witcher.health)

                    #print("Oils: ", witcher.oils)
                    #print("Health:", witcher.health)
                else: 
                    run = False
                    print("You lost")
        
        




