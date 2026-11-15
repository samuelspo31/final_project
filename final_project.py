import pygame
pygame.init()
from utilites import *
screen = pygame.display.set_mode((1280, 640))
from player import Player

hero = Player((200,100))

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            quit_game()
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            running = False
        
    screen.fill((68,216,242))
    screen.blit(text_1,(text_1_rect))
    pygame.display.flip()
    

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            
        hero.move()
    screen.fill((68,216,242))
    hero.update()
    hero.draw(screen)
    pygame.display.flip()
pygame.quit()

#if event.type == pygame.KEYDOWN and event.key == pygame.K_a:
            
    