import pygame
from utilities import *
pygame.init()
from structure import *
jump_sound = pygame.mixer.Sound('sfx_jump.ogg')

class Player(pygame.sprite.Sprite):
    def __init__(self, position):
        super().__init__()
        self.character_sheet = pygame.image.load('spritesheet-characters-default.png').convert_alpha() #convert alpha is similar to SRCALPHA, gets rid of messy background pixels in the whole sheet
        self.image = pygame.Rect(387,0,128,128)
        self.brown_idle = (387,0,128,128)
        
        self.brown_right = pygame.Rect(645,0,128,128)
        self.brown_left =pygame.Rect(516,0,128,128)
        self.brown_jump = pygame.Rect(774,0,128,128)
        self.rect = pygame.Rect(0,0,96,96)
        self.rect.center = position
        self.vx = 0
        self.vy = 0
        
        self.gain_powerup = False
        self.face = 'right'
        self.health = 2
        self.health_timer = 0
        
    def update(self, blocks, coins, powerups):
        if self.health_timer > 0:
            self.health_timer -= 1
        pressed_key = pygame.key.get_pressed()
        #all horizontal movements
        if pressed_key[pygame.K_d]:
            self.image = self.brown_right #if we move right, a new image blits
            self.vx = 7
            self.face = 'right' #for fireball direction
        elif pressed_key[pygame.K_a]:
            self.image = self.brown_left
            self.vx = -7
            self.face = 'left'
        else:       
            self.image = self.brown_idle
            self.vx = 0
        
        #implentation of physics, if the player hits a block, the velocity will change to 0
        self.rect.x += self.vx
        for block in blocks:
            if self.rect.colliderect(block.rect):
                if self.vx > 0:
                    self.rect.right = block.rect.left
                if self.vx < 0:
                    self.rect.left = block.rect.right
                
        self.vy += .5 #Gravity
        self.rect.y += self.vy
        ground = False
        ceiling = False #setting a ground and ceiling for vertical physics
        #ground and block physics
        #ground physics and dynamic tiles
        for block in blocks:
            if self.rect.colliderect(block.rect): # if player collides with each block, this happens
                if self.vy > 0:
                    self.rect.bottom = block.rect.top #if the player is falling, and their bottom rect touches a block, they will be standing still
                    self.vy = 0
                    ground = True
                elif self.vy < 0:
                    ceiling = True
                    ceiling_bottom = block.rect.bottom
                    if block.letter == 'C':
                        coins.append(Coin(block.rect.x, block.rect.y -64))#if block is a coin block and you collide with it, it spawns a coin
                        block.letter = 'N'  
                        block.image = block.inactive_coinblock #becomes inactive once you collide with it
                    elif block.letter == 'B':
                        powerups.append(Powerup(block.rect.x, block.rect.y -64))# if we collide with a powerup block, it will append a powerup to the list
                        block.letter = 'I'
                        block.image = block.inactive_powerblock
                #a series of classes will be added to a list in the main loop, from there each class will be drawn accordingly
        #vertical physics
        if ceiling:
            self.rect.top = ceiling_bottom
            self.vy = 0
        # vertical movement         
        if pressed_key[pygame.K_w] and ground:
                self.vy -= 15
                pygame.mixer.Sound.play(jump_sound)
        if self.vy < 0:
            self.image = self.brown_jump
                
    def draw(self, screen):
        screen.blit(self.character_sheet, (self.rect.x -16, self.rect.y - 32), self.image) #blits the image from its source (character_sheet) on a certain area which is self.rect
        # drawing less pixels on the character so the physics looks cleaner
        