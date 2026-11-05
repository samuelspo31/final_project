import pygame
from utilities import *

class Player(pygame.sprite.Sprite):
    def __init__(self, position):
        self.position = position
        
        