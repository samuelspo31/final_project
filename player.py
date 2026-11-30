import pygame
from utilites import *
pygame.init()
from structure import *

class Player(pygame.sprite.Sprite):
    def __init__(self, position):
        super().__init__()
        self.character_sheet = pygame.image.load('spritesheet-characters-default.png').convert_alpha()
        self.image = pygame.Rect(387,0,128,128)
        self.brown_idle = (387,0,128,128)
        
        self.brown_right = pygame.Rect(645,0,128,128)
        self.brown_left =pygame.Rect(516,0,128,128)
        self.brown_jump = pygame.Rect(774,0,128,128)
        self.rect = pygame.Rect(0,0,96,96)
        self.rect.center = position
        self.vx = 0
        self.vy = 0
        
    def handle_event(self, event):
        pass
        
        
    def update(self, blocks, coins):
        pressed_key = pygame.key.get_pressed()
        
        if pressed_key[pygame.K_d]:
            self.image = self.brown_right
            self.vx = 7
        elif pressed_key[pygame.K_a]:
            self.image = self.brown_left
            self.vx = -7
        else:       
            self.image = self.brown_idle
            self.vx = 0
            
        self.rect.x += self.vx
        for block in blocks:
            if self.rect.colliderect(block.rect):
                if self.vx > 0:
                    self.rect.right = block.rect.left
                if self.vx < 0:
                    self.rect.left = block.rect.right    
        
        self.vy += .5
        self.rect.y += self.vy
        ground = False
        ceiling = False
        for block in blocks:
            if self.rect.colliderect(block.rect):
                if self.vy > 0:
                    self.rect.bottom = block.rect.top
                    self.vy = 0
                    ground = True
                elif self.vy < 0:
                    ceiling = True
                    ceiling_bottom = block.rect.bottom
                    if block.letter == 'C':
                        coins.append(Coin(block.rect.x, block.rect.y -64))
                        block.letter = 'N'
                        block.image = block.inactive_coinblock
        if ceiling:
            self.rect.top = ceiling_bottom
            self.vy = 0
                    
        if pressed_key[pygame.K_w] and ground:
                self.vy -= 15
        if self.vy < 0:
            self.image = self.brown_jump
        
                
    def draw(self, screen):
        screen.blit(self.character_sheet, (self.rect.x -16, self.rect.y - 32), self.image) #blits the image from its source (character_sheet) on a certain area which is self.rect
        # drawing less pixels on the character so the physics looks cleaner
        