import pygame
pygame.init()
from utilites import *
from structure import *
screen = pygame.display.set_mode((1280, 640))
clock = pygame.Clock()
import time

from player import Player
my_screen = 'level_1' #using this variable to set up multiple levels/screens
hero = Player((64,640-128))
level1_blocks = create_level(scene_1)
level2_blocks = create_level(scene_2)
level3_blocks = create_level(scene_3)
level4_blocks = create_level(scene_4)
level5_blocks = create_level(scene_5)
score = 0
coins = []
powerups = []
fireballs = []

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
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            if hero.gain_powerup:
                fireballs.append(Fireball(hero.rect.centerx, hero.rect.centery, hero.face))
    if my_screen == 'level_1':
            
        if hero.rect.left > 1280: #when character's left rectanlge goes past screen, a new screen blits
            my_screen = 'level_2'
            coins = []
            hero.rect.bottom = 640-64
            hero.rect.left = 0 # sets new position for next screen
        screen.fill((68,216,242))
        
        for blocks in level1_blocks:
            blocks.draw(screen)
        for coin in coins:
            coin.draw(screen)
        hero.update(level1_blocks,coins,powerups)
        hero.draw(screen)
    
        
    elif my_screen == 'level_2':
        if hero.rect.left > 1280:
            my_screen = 'level_3'
            hero.rect.left = 0
            coins = []
        
        screen.fill((68,216,242))
        for blocks in level2_blocks:
            blocks.draw(screen)
        for coin in coins:
            coin.draw(screen)
        hero.update(level2_blocks,coins,powerups)
        hero.draw(screen)
    
        
    elif my_screen == 'level_3':
        if hero.rect.left > 1280:
            my_screen = 'level_4'
            hero.rect.left = 0
            coins = []
        
        screen.fill((68,216,242))
        for blocks in level3_blocks:
            blocks.draw(screen)
        for coin in coins:
            coin.draw(screen)
        hero.update(level3_blocks,coins,powerups)
        hero.draw(screen)
    
        
    elif my_screen == 'level_4':
        if hero.rect.left > 1280:
            my_screen = 'level_5'
            hero.rect.left = 0
            coins = []
            
        screen.fill((68,216,242))
        for blocks in level4_blocks:
            blocks.draw(screen)
        for coin in coins:
            coin.draw(screen)
        hero.update(level4_blocks,coins,powerups)
        hero.draw(screen)
    
        
    elif my_screen == 'level_5':
        if hero.rect.left > 1280:
            coins = []
            running = False
        screen.fill((68,216,242))
        for blocks in level5_blocks:
            blocks.draw(screen)
        for coin in coins:
            coin.draw(screen)
        hero.update(level5_blocks,coins,powerups)
        hero.draw(screen)
    if hero.rect.top > 640 or hero.health == 0:
        running = False
    for coin in coins:
        if hero.rect.colliderect(coin.rect):
            coins.remove(coin) # used this for the level with two coins, that way when you collide with one, they both don't disappear
            score += 10
    for powerup in powerups:
        powerup.draw(screen)
        if hero.rect.colliderect(powerup.rect):
            powerups.remove(powerup)
            hero.gain_powerup = True
            score += 50
            if hero.health < 3:
                hero.health += 1
    for fireball in fireballs:
        fireball.update()
        fireball.draw(screen)
        if fireball.rect.right < 0 or fireball.rect.left >1280:
            fireballs.remove(fireball)
    score_text = small_font.render(f"{score}", True, (100, 84, 27))
    score_text_rect = (32, 32)
    screen.blit(score_text,(score_text_rect))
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

            