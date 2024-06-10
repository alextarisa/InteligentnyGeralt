import pygame
import os
from halfObstacles import HalfObstacles
from obstacles import Obstacle
from oil import Oil
from constants import SQUARE_SIDE, GSIZE_H, GSIZE_W
import random
from ga import GA_COORDS


class Monster(Oil):
    def __init__(self, name, level, monster_type, coordinates, susceptibility, screen):
        super().__init__(susceptibility)
        self.screen = screen
        self.name = name
        self.level = level
        self.type = monster_type
        self.monster_coordinates = coordinates
        #self.monster_image = pygame.image.load(os.path.join("Img", "Monsters", f"{name}.png")).convert_alpha()
        self.monster_image = pygame.image.load(os.path.join("NN_test", f"{name}.png")).convert_alpha()
        self.monster_image = pygame.transform.scale(self.monster_image, (SQUARE_SIDE,SQUARE_SIDE))
        self.rect = self.monster_image.get_rect(topleft=(self.monster_coordinates[0] * SQUARE_SIDE, self.monster_coordinates[1] * SQUARE_SIDE))
        self.obstacles = Obstacle(screen)
        self.halfObstacles = HalfObstacles(screen)
        

    def listof_monsters(screen):
        return [Monster("bear1", 1, "beast",(0,5), "olej_vs_bestia", screen),
            Monster("wolf1", 2, "beast",(20,2), "olej_vs_bestia", screen),
            Monster("gryf1", 3, "hybrid", (16,11), "olej_vs_hybryda", screen),
            ]

    def initaial_monster_list(screen):
        monsters = []
        for i in range(3, 6):
            mon = Monster("bear1", 1, "beast",GA_COORDS[i], "olej_vs_bestia", screen)
            monsters.append(mon)
        for i in range(6,11):
            mon = Monster("wolf1", 2, "beast",GA_COORDS[i], "olej_vs_bestia", screen)
            monsters.append(mon)
        for i in range(11, len(GA_COORDS)):
            mon = Monster("gryf1", 3, "hybrid", GA_COORDS[i], "olej_vs_hybryda", screen)
            monsters.append(mon)

        return monsters
        
    def draw_monster(self):
        self.screen.blit(self.monster_image, self.rect)
    
    def monster_types(level, monster_coordinates,screen):
        return [Monster("bear1", level, "beast", monster_coordinates, "olej_vs_bestia", screen),
                Monster("bear2", level, "beast", monster_coordinates, "olej_vs_bestia", screen),
                Monster("bear3", level, "beast", monster_coordinates, "olej_vs_bestia", screen),
                Monster("gryf1", level, "hybrid", monster_coordinates, "olej_vs_hybryda", screen),
                Monster("gryf2", level, "hybrid", monster_coordinates, "olej_vs_hybryda", screen),
                Monster("gryf3", level, "hybrid", monster_coordinates, "olej_vs_hybryda", screen),
                Monster("wolf1", level, "beast", monster_coordinates, "olej_vs_bestia", screen),
                Monster("wolf2", level, "beast", monster_coordinates, "olej_vs_bestia", screen),
                Monster("wolf3", level, "beast", monster_coordinates, "olej_vs_bestia", screen),
                ]
    
    def spawn_monster(monsters, witcher_level, screen, npcs):
        # Determine the level of the new monster based on the witcher's level
        if all(monster.level > witcher_level for monster in monsters):
            level = random.randint(1, witcher_level+1)
        else:
            level = random.randint(2, witcher_level + 4)

        # Generate random coordinates for the new monster
        coordinates = (random.randint(0, GSIZE_W - 1), random.randint(0, GSIZE_H - 1))
        # Ensure the new monster does not spawn on an obstacle
        while coordinates in Obstacle(screen).obstacles_coordinates or any(monster.monster_coordinates == coordinates for monster in monsters) or any(npc.npc_coordinates == coordinates for npc in npcs):
            coordinates = (random.randint(0, GSIZE_W - 1), random.randint(0, GSIZE_H - 1))

        # Randomly select a monster type from the list
        selected_monster_type = random.choice(Monster.monster_types(level, coordinates, screen))

        # Create a new monster instance with the selected type, level, and coordinates
        new_monster = Monster(selected_monster_type.name, level, selected_monster_type.type, coordinates, selected_monster_type.susceptibility, screen)

        # Add the new monster to the list of monsters
        monsters.append(new_monster)

