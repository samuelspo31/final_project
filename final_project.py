import pygame
pygame.init()
from utilites import *
screen = pygame.display.set_mode((1280, 640))

from player import Player
my_screen = 'level_1' #using this variable to set up multiple levels/screens
hero = Player((200,100))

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
            
        hero.move()
        screen.fill((68,216,242))
        hero.update()
        hero.draw(screen)
        
    if my_screen == 'level_2':
        if hero.rect.left > 1280:
            my_screen = 'level_3'
            hero.rect.left = 0
            
        hero.move()
        screen.fill((68,216,242))
        hero.update()
        hero.draw(screen)
        
    if my_screen == 'level_3':
        if hero.rect.left > 1280:
            my_screen = 'level_4'
            hero.rect.left = 0
            
        hero.move()
        screen.fill((68,216,242))
        hero.update()
        hero.draw(screen)
        
    if my_screen == 'level_4':
        if hero.rect.left > 1280:
            my_screen = 'level_5'
            hero.rect.left = 0
            
        hero.move()
        screen.fill((68,216,242))
        hero.update()
        hero.draw(screen)
        
    if my_screen == 'level_5':
        if hero.rect.left > 1280:
            running = False
            
        hero.move()
        screen.fill((68,216,242))
        hero.update()
        hero.draw(screen)
    pygame.display.flip()
    
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            quit_game()
        
    screen.fill((68,216,242))
    screen.blit(text_1,(text_1_rect))
    pygame.display.flip()
pygame.quit()

#if event.type == pygame.KEYDOWN and event.key == pygame.K_a:
            
    