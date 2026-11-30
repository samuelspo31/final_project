import pygame
from utilites import *
pygame.init()

class Structure(pygame.sprite.Sprite):
    def __init__(self, letter, x, y): 
        super().__init__()
        self.rect = pygame.Rect(x,y,64,64)
        self.tilemap = pygame.image.load('spritesheet-tiles-default.png').convert_alpha()
        
        
        active_powerblock = pygame.Rect(325, 0, 64, 64)
        inactive_powerblock =  pygame.Rect(390, 0, 64, 64)  
        ground = pygame.Rect(715,585, 64,64)
        platform = pygame.Rect(1040, 0,64,64)
        
        if letter == 'G':
            self.image = ground
        elif letter == 'B':
            self.image = active_powerblock
        elif letter == 'I':
            self.image = inactive_powerblock
        elif letter == 'P':
            self.image = platform
                          
    def draw(self, screen):
        screen.blit(self.tilemap, self.rect, self.image)

def create_level(level):
        blocks = []
        y = 0
        for row in level:
            x = 0
            for letter in row:
                if letter in ('G', 'B', 'I', 'P'):
                    blocks.append(Structure(letter,x,y))
                x+=64
            y+=64
        return blocks
        
        
        
        
        
