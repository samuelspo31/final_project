import pygame
from utilites import *
pygame.init()

class Structure(pygame.sprite.Sprite):
    def __init__(self, position):
        super().__init__()
        self.position = position
        self.tilemap = pygame.image.load('spritesheet-enemies-default.png').convert_alpha()
        
        levels = [level_1, level_2, level_3, level_4, level_5]
        active_powerblock = pygame.Rect(325, 0, 64, 64)
        inactive_powerblock = pygame.Rect(390, 0, 64, 64)
        ground = pygame.Rect(715,585, 64,64)
        platform = pygame.Rect(1040, 0,64,64)
        
#make dictionary or make list
#each level should have a different structure
#floor, platform, powerblock, etc. 