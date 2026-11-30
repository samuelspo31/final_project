import pygame
pygame.init()
from utilites import *
from structure import *
screen = pygame.display.set_mode((1280, 640))
clock = pygame.Clock()
import time

from player import Player
my_screen = 'level_1' #using this variable to set up multiple levels/screens
hero = Player((64,640-64))
level1_blocks = create_level(scene_1)
level2_blocks = create_level(scene_2)
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            quit_game()
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE: #hitting spacebar will transfer player to playing screen
            running = False
            
    screen.fill((68,216,242))
    screen.blit(text_1,(text_1_rect))
    pygame.display.flip()
    

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = quit_game()
    if my_screen == 'level_1':
            
        if hero.rect.left > 1280: #when character's left rectanlge goes past screen, a new screen blits
            my_screen = 'level_2'
            hero.rect.left = 0 # sets new position for next screen
            
        screen.fill((68,216,242))
        
        for blocks in level1_blocks:
            blocks.draw(screen)
        hero.update()
        hero.draw(screen)
        
        
    if my_screen == 'level_2':
        if hero.rect.left > 1280:
            my_screen = 'level_3'
            hero.rect.left = 0
            
        
        screen.fill((68,216,242))
        for blocks in level2_blocks:
            blocks.draw(screen)
        hero.update()
        hero.draw(screen)
        
    if my_screen == 'level_3':
        if hero.rect.left > 1280:
            my_screen = 'level_4'
            hero.rect.left = 0
            
        
        screen.fill((68,216,242))
        hero.update()
        hero.draw(screen)
        
    if my_screen == 'level_4':
        if hero.rect.left > 1280:
            my_screen = 'level_5'
            hero.rect.left = 0
            
        screen.fill((68,216,242))
        hero.update()
        hero.draw(screen)
        
    if my_screen == 'level_5':
        if hero.rect.left > 1280:
            running = False
            
        screen.fill((68,216,242))
        hero.update()
        hero.draw(screen)
    
    clock.tick(60)
    pygame.display.flip()
    
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            quit_game()
        
    screen.fill((68,216,242))
    screen.blit(text_2,(text_2_rect))
    pygame.display.flip()
pygame.quit()

#if event.type == pygame.KEYDOWN and event.key == pygame.K_a:
            
    