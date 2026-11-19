import pygame
pygame.init()
from utilites import *
class Enemy(pygame.sprite.Sprite):
    def __init__(self, position):
        super().__init__()
        self.position = position
        
        self.enemy_sheet = pygame.image.load('spritesheet-enemies-default.png').convert_alpha()
        
        
#plan: take what I'm applying to the hero and apply it to the enemies
# have enemies traverse a certain area or go after player
#health, speed
