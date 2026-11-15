import pygame
from utilites import *
pygame.init()

class Player(pygame.sprite.Sprite):
    def __init__(self, position):
        super().__init__()
        character_sheet = pygame.image.load('spritesheet-characters-default.png').convert_alpha() #allows a new image with all pixels to be blitted on the Surface
        self.image = pygame.Surface((128,128), pygame.SRCALPHA)
        self.image.blit(character_sheet,(0,0), (387, 0, 128,128))
        self.rect = self.image.get_rect()
        self.rect.center = position
        
        self.vx = 0
        self.vy = 0
    
    def handle_event(self, event):
        pass
        
        
    def update(self):
        self.rect.x += self.vx
        self.rect.y += self.vy
    
    def move(self):
        
        pressed_key = pygame.key.get_pressed() # 
        if pressed_key[pygame.K_d]:
            self.image.blit(character_sheet, (0,0), (645,0,128,128))
            self.vx = 1
        elif pressed_key[pygame.K_a]:
            self.image.blit(character_sheet, (0,0), (516, 0, 128,128))
            self.vx = -1
        else:
            self.image.blit(character_sheet,(0,0), (387, 0, 128,128))
            self.vx = 0
                
    def draw(self, screen):
        screen.blit(self.image, self.rect)