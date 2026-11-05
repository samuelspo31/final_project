import pygame
from utilites import *
pygame.init()

class Player(pygame.sprite.Sprite):
    def __init__(self, position):
        super().__init__()
        
        self.image = pygame.Surface((128,128), pygame.SRCALPHA)
        self.image.blit(character_sheet,(0,0), (645, 0, 128,128))
        self.rect = self.image.get_rect()
        self.rect.center = position
    
    def handle_event(self, event):
        pass
        
        
    def update(self):
        pass
    
    def move(self):
        for event in pygame.event.get():
            if event.type == pygame.KEYDOWN and event.key == pygame.K_d:
                self.image.blit(character_sheet(0,0), (129,129,128,128))
                
    def draw(self, screen):
        screen.blit(self.image, self.rect)