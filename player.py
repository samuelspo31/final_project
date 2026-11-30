import pygame
from utilites import *
pygame.init()


class Player(pygame.sprite.Sprite):
    def __init__(self, position):
        super().__init__()
        self.character_sheet = pygame.image.load('spritesheet-characters-default.png').convert_alpha()
        self.image = pygame.Rect(387,0,128,128)
        
        self.brown_idle = (387,0,128,128)
        
        self.brown_right = pygame.Rect(645,0,128,128)
        self.brown_left =pygame.Rect(516,0,128,128)
        self.brown_jump = pygame.Rect(774,0,128,128)
        self.rect = pygame.Rect(0,0,128,128)
        self.rect.center = position
        # use something instead of rect here
        self.vx = 0
        self.vy = 0
        
    def handle_event(self, event):
        pass
        
        
    def update(self):
        self.vy += .05
        pressed_key = pygame.key.get_pressed()
        if pressed_key[pygame.K_d]:
            self.image = self.brown_right
            self.vx = 5
        elif pressed_key[pygame.K_a]:
            self.image = self.brown_left
            self.vx = -5
        else:       
            self.image = self.brown_idle
            self.vx = 0
        
        if self.rect.bottom == 640: #will change to collide with ground
            self.vy = 0
            if pressed_key[pygame.K_w]: #if the rect is at 640, then you can only jump
                self.vy -= 5
        if self.vy < 0:
            self.image = self.brown_jump
        
        self.rect.x += self.vx
        self.rect.y += self.vy
       
            
    def move(self):
        pass
        
                
    def draw(self, screen):
        screen.blit(self.character_sheet, self.rect, self.image)
        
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
        