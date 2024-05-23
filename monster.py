import pygame
import os
from halfObstacles import HalfObstacles
from obstacles import Obstacle
from oil import Oil
from constants import SQUARE_SIDE, GSIZE_H, GSIZE_W
import random

MAX_MONSTERS = 6
global spawning
spawning = True

class Monster(Oil):
    def __init__(self, name, level, monster_type, coordinates, susceptibility, screen):
        super().__init__(susceptibility)
        self.screen = screen
        self.name = name
        self.level = level
        self.type = monster_type
        self.monster_coordinates = coordinates
        self.monster_image = pygame.image.load(os.path.join("Img", "Monsters", f"{name}.png")).convert_alpha()
        self.monster_image = pygame.transform.scale(self.monster_image, (SQUARE_SIDE,SQUARE_SIDE))
        self.rect = self.monster_image.get_rect(topleft=(self.monster_coordinates[0] * SQUARE_SIDE, self.monster_coordinates[1] * SQUARE_SIDE))
        self.obstacles = Obstacle(screen)
        self.halfObstacles = HalfObstacles(screen)
        

    def listof_monsters(screen):
        return [Monster("bear", 1, "beast",(0,5), "olej_vs_bestia", screen),
            Monster("wolf", 2, "beast",(20,2), "olej_vs_bestia", screen),
            Monster("boar", 3, "beast", (16,11), "olej_vs_bestia", screen),
            ]
        
        

    def draw_monster(self):
        self.screen.blit(self.monster_image, self.rect)

    def monster_types(level, monster_coordinates,screen):
        return [Monster("boar", level, "beast", monster_coordinates, "olej_vs_bestia", screen),
                Monster("bear", level, "beast", monster_coordinates, "olej_vs_bestia", screen),
                Monster("wolf", level, "beast", monster_coordinates, "olej_vs_bestia", screen),
                Monster("cursed", level, "cursed", monster_coordinates, "olej_vs_przeklety", screen),
                Monster("forktail", level, "draconid", monster_coordinates, "olej_vs_drakonid", screen),
                Monster("basilisk", level, "draconid", monster_coordinates, "olej_vs_drakonid", screen),
                Monster("siren", level, "hybrid", monster_coordinates, "olej_vs_hybryda", screen),
                Monster("succubus", level, "hybrid", monster_coordinates, "olej_vs_hybryda", screen),
                ]
    
    def spawn_monster(monsters, witcher_level, screen):
        global spawning
        if len(monsters) < 6 and spawning:
            # Determine the level of the new monster based on the witcher's level
            if all(monster.level > witcher_level for monster in monsters):
                level = random.randint(1, witcher_level)
            else:
                level = random.randint(1, witcher_level + 2)

            # Generate random coordinates for the new monster
            coordinates = (random.randint(0, GSIZE_W - 1), random.randint(0, GSIZE_H - 1))
            # Ensure the new monster does not spawn on an obstacle
            while coordinates in Obstacle(screen).obstacles_coordinates or any(monster.monster_coordinates == coordinates for monster in monsters):
                coordinates = (random.randint(0, GSIZE_W - 1), random.randint(0, GSIZE_H - 1))

            # Randomly select a monster type from the list
            selected_monster_type = random.choice(Monster.monster_types(level, coordinates, screen))

            # Create a new monster instance with the selected type, level, and coordinates
            new_monster = Monster(selected_monster_type.name, level, selected_monster_type.type, coordinates, selected_monster_type.susceptibility, screen)

            # Add the new monster to the list of monsters
            monsters.append(new_monster)

        else:
            spawning = False

