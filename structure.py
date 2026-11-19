import pygame

class Structure(pygame.sprite.Sprite):
    def __init__(self, position):
        super().__init__()
        self.position = position
        