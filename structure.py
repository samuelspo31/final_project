import pygame
from utilities import *
pygame.init()
from random import randint

class Structure(pygame.sprite.Sprite):
    def __init__(self, letter, x, y): 
        super().__init__()
        self.rect = pygame.Rect(x,y,64,64)
        self.letter = letter
        self.tilemap = pygame.image.load('spritesheet-tiles-default.png').convert_alpha()
        
        #set of blocks
        active_powerblock = pygame.Rect(390, 0, 64, 64)
        self.inactive_powerblock =  pygame.Rect(325, 0, 64, 64)  
        ground = pygame.Rect(715,585, 64,64)
        platform = pygame.Rect(1040, 0,64,64)
        active_coinblock = pygame.Rect(130,0,64,64)
        self.inactive_coinblock = pygame.Rect(65,0,64,64)
        self.rope = pygame.Rect(715,390,64,64)
        self.rope_surface = pygame.Rect(650,390,64,64)
        self.flag = pygame.Rect(780,130,64,64)
        
        #a loop used to see what letter is in what scene
        if letter == 'G':
            self.image = ground
        elif letter == 'B':
            self.image = active_powerblock
        elif letter == 'I':
            self.image = self.inactive_powerblock
        elif letter == 'P':
            self.image = platform
        elif letter == 'C':
            self.image = active_coinblock
        elif letter == 'N':
            self.image = self.inactive_coinblock
        elif letter == 'R':
            self.image = self.rope
        elif letter == 'F':
            self.image = self.rope_surface
        elif letter == 'W':
            self.image = self.flag
            self.rect = pygame.Rect(x+22, y, 64,64) #moving self.rect so that the flag looks aligned to the ropes
            
    def draw(self, screen):
        screen.blit(self.tilemap, self.rect, self.image)
        
def create_level(scene):
        blocks = [] #will contain every block I will use
        y = 0 #starts at the top of the screen
        for row in scene: 
            x = 0 #starts at the left of the screen
            for letter in row:
                if letter in ('G', 'B', 'I', 'P', 'C', 'N', 'R', 'F', 'W'):
                    blocks.append(Structure(letter,x,y)) #appends the image to the list
                x+=64
            y+=64 #by adding x and y, a block will be blitted at a certain x and y
        return blocks #returns the blocks in a level
        
class Coin(pygame.sprite.Sprite):
    def __init__(self, x,y):
        super().__init__()
        self.rect = pygame.Rect(x,y,64,64)
        self.tilemap = pygame.image.load('spritesheet-tiles-default.png').convert_alpha()
        self.image = pygame.Rect(0,130,64,64)
        
    def draw(self, screen):
        screen.blit(self.tilemap, self.rect, self.image)
    
class Powerup(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.rect = pygame.Rect(x,y,64,64)
        self.tilemap = pygame.image.load('spritesheet-tiles-default.png').convert_alpha()
        self.image = pygame.Rect(325,195,64,64)
        
    def draw(self, screen):
        screen.blit(self.tilemap, self.rect, self.image)
    
class Fireball(pygame.sprite.Sprite):
    def __init__(self,x,y,direction):
        super().__init__()
        self.rect = pygame.Rect(x,y,25,25)
        #will fire right is player's last movement was right
        if direction == 'right':
            self.vx = 12
        else:
            self.vx = -12
        self.image = pygame.image.load('fireball.png')
        self.image.set_colorkey((255,255,255))
    def update(self):
        self.rect.x += self.vx
        
    def draw(self,screen):
        screen.blit(self.image, self.rect)
        
class Spike(pygame.sprite.Sprite):
    def __init__(self, x, y, min_y, max_y, speed = 3):
        super().__init__()
        self.enemy_sheet = pygame.image.load('spritesheet-enemies-default.png').convert_alpha()
        self.image = pygame.Rect(0,260,64,64)
        self.rect = pygame.Rect(x,y,64,64)
        self.min_y = min_y
        self.max_y = max_y
        self.vy = speed
        
    def update(self,hero):
        #will have a stationary x position but will move up and down
        self.rect.y += self.vy
        if self.rect.top <= self.min_y or self.rect.bottom >= self.max_y:
            self.vy *= -1
            
    def draw(self,screen):
        screen.blit(self.enemy_sheet, self.rect, self.image)
        
class Blob(pygame.sprite.Sprite):
    def __init__(self, x, y, speed = 2):
        super().__init__()
        self.enemy_sheet = pygame.image.load('spritesheet-enemies-default.png').convert_alpha()
        self.image = pygame.Rect(0,325,64,64)
        self.rect = pygame.Rect(x,y,64,64)
        self.speed = speed
        
    def update(self,hero):
        #horizontal speed that will track the player
        if self.rect.centerx < hero.rect.centerx:
            self.rect.x += self.speed
        elif self.rect.centerx > hero.rect.centerx:
            self.rect.x -= self.speed
        #vertical speed that tracks the player
        if self.rect.centery < hero.rect.centery:
            self.rect.y += self.speed
        elif self.rect.centery > hero.rect.centery:
            self.rect.y -= self.speed
    
    def draw(self, screen):
        screen.blit(self.enemy_sheet, self.rect, self.image)

#slime class is the same as Spike but moves in the x direction
class Slime(pygame.sprite.Sprite):
    def __init__(self, x, y, min_x, max_x, speed):
        super().__init__()
        self.enemy_sheet = pygame.image.load('spritesheet-enemies-default.png').convert_alpha()
        self.image = pygame.Rect(65, 390, 64, 64)
        self.rect = pygame.Rect(x,y,64,64)
        self.min_x = min_x
        self.max_x = max_x
        self.vx = speed
        
    def update(self,hero):
        #will have a stationary y position but will move left and right
        self.rect.x += self.vx
        if self.rect.left <= self.min_x or self.rect.right >= self.max_x:
            self.vx *= -1
            
    def draw(self,screen):
        screen.blit(self.enemy_sheet, self.rect, self.image)

