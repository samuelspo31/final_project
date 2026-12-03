import pygame
pygame.init()
from utilities import *
from structure import *
screen = pygame.display.set_mode((1280, 640))
clock = pygame.Clock()
import time

from player import Player
my_screen = 'level_1' #using this variable to set up multiple levels/screens
hero = Player((64,640-128))

state = "Game Over"

level1_blocks = create_level(scene_1) #assigning a variable to this function which becomes a list
level2_blocks = create_level(scene_2) #create_level() is taking a scene, going through it, and creating a list of block used, and their locations
level3_blocks = create_level(scene_3)
level4_blocks = create_level(scene_4)
level5_blocks = create_level(scene_5)
#set initial conditions
score = 0
coins = []
powerups = []
fireballs = []
#list of enemies for each level
level_1_enemies = [Blob(1000, 640-64),
                   Slime(16*64, 8*64, 12*64, 18*64, 1)]
level_2_enemies = [Spike(8*64, 320, 64*3, 640),
                   Spike(7*64, 500, 64*3, 640)]
level_3_enemies = [Spike(9*64, 300, 64*4, 640-64),
                   Spike(8*64, 300, 64*4, 640-64)]
level_4_enemies = [Blob(1200, 500, speed = 1),
                   Blob(500, 320),
                   Slime(14*64, 5*64, 14*64, 18*64, 3)]
level_5_enemies = [Blob(1120, 640-64, speed = 4),
                   Spike(7*64, 320, 0, 640)]
enemies = level_1_enemies
#first main screen loop
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            quit_game()
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE: #hitting spacebar will transfer player to playing screen
            running = False
            
    screen.fill((68,216,242))
    screen.blit(text_1,(text_1_rect))
    screen.blit(instructions,(instructions_rect))
    screen.blit(instructions_1, (instructions_1_rect))
    pygame.display.flip()
    
#gameplay loop
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = quit_game()
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            if hero.gain_powerup:
                fireballs.append(Fireball(hero.rect.centerx, hero.rect.centery, hero.face))
                pygame.mixer.Sound.play(throw_sound)
                # if you hit spacebar and gain a powerup, you can shoot fireballs
    if my_screen == 'level_1':
            
        if hero.rect.left > 1280: #when character's left rectanlge goes past screen, a new screen blits
            my_screen = 'level_2'
            coins = [] #resetting coins to nothing so that they don't stay on the screen when not picked up
            powerups = []
            score += 50
            enemies = level_2_enemies
            hero.rect.left = 0 # sets new position for next screen
        
        screen.fill((68,216,242))     
        for blocks in level1_blocks: #draws the level
            blocks.draw(screen)
        for coin in coins: # draws the coins
            coin.draw(screen)
        hero.update(level1_blocks,coins,powerups)
        hero.draw(screen)
        
    elif my_screen == 'level_2':
        if hero.rect.left > 1280:
            my_screen = 'level_3'
            hero.rect.left = 0
            coins = []
            powerups = []
            score += 50
            enemies = level_3_enemies
            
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
            powerups = []
            score += 50
            enemies = level_4_enemies
            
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
            score += 50
            powerups = []
            enemies = level_5_enemies
            
        screen.fill((68,216,242))
        for blocks in level4_blocks:
            blocks.draw(screen)
        for coin in coins:
            coin.draw(screen)
        hero.update(level4_blocks,coins,powerups)
        hero.draw(screen)
    
        
    elif my_screen == 'level_5':
        #this loop tests when the character hits the flag and at what height
        if hero.rect.right > 18*64 - 32:
            state = "You Win!"
            coins = []
            running = False
            enemies = []
            powerups = []
            fireballs = []
            #gives a certain score if the player is at a certain height when he touches the flag
            if hero.rect.bottom < 3*64:
                score += 250
            else:
                score +=50
            
        screen.fill((68,216,242))
        for blocks in level5_blocks:
            blocks.draw(screen)
            
        for coin in coins:
            coin.draw(screen)
        hero.update(level5_blocks,coins,powerups)
        hero.draw(screen)
            
    if hero.rect.top > 640 or hero.health == 0:
        running = False #if hero falls or dies game is over
            
    for coin in coins:
        if hero.rect.colliderect(coin.rect):
            coins.remove(coin) # used this for the level with two coins, that way when you collide with one, they both don't disappear
            score += 10
            pygame.mixer.Sound.play(coin_sound)
            
    for powerup in powerups: # if there is a powerup in the list, this loop happens
        powerup.draw(screen)
        if hero.rect.colliderect(powerup.rect):
            powerups.remove(powerup)
            hero.gain_powerup = True
            score += 50
            pygame.mixer.Sound.play(gem_sound)
            if hero.health < 3:
                hero.health += 1
                
    for fireball in fireballs:
        fireball.update()
        fireball.draw(screen)
        if fireball.rect.right < 0 or fireball.rect.left >1280:
            fireballs.remove(fireball)
            
    for enemy in enemies: #drawing the enemy and implementing a health/collide system
        enemy.update(hero)
        enemy.draw(screen)
        if hero.rect.colliderect(enemy.rect) and hero.health_timer == 0: #if we collide with enemy and we haven't hit an enemy, we lose health and gain time before we can do so again
            hero.health -= 1
            hero.health_timer = 120
            pygame.mixer.Sound.play(hurt_sound)
        for fireball in fireballs:
            if fireball.rect.colliderect(enemy.rect):
                fireballs.remove(fireball)
                enemies.remove(enemy)
                score += 50
    #dynamic texts for the game, one for health and one for score
    health_text = smaller_font.render(f"Health: {hero.health}", True, (121,84,57))
    health_text_rect = (17*64,32)
    screen.blit(health_text, (health_text_rect))            
    score_text = small_font.render(f"{score}", True, (100, 84, 27))
    score_text_rect = (32, 32)
    screen.blit(score_text,(score_text_rect))
    clock.tick(60)
    pygame.display.flip()
    
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT or event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            quit_game()
        
    screen.fill((68,216,242))
    text_2 = font.render(f"{state}", True, (242, 168, 54))
    screen.blit(text_2,(text_2_rect))
    final_score_text = small_font.render(f"Your final score is: {score}", True, (121,84,57))
    final_score_text_rect = (320,320)
    screen.blit(final_score_text, (final_score_text_rect))
    pygame.display.flip()
pygame.quit()
