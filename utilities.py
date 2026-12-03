import pygame
pygame.init()

def quit_game(): #if the user clicks to exit out of the screen, it will end the program
    pygame.quit()
    exit(0)
    
character_sheet = pygame.image.load('spritesheet-characters-default.png')
enemy_sheet = pygame.image.load('spritesheet-enemies-default.png')
tilemap = pygame.image.load('spritesheet-tiles-default.png')

font = pygame.font.Font('KarmaFuture.ttf', 100)
small_font = pygame.font.Font('KarmaFuture.ttf', 60)
smaller_font = pygame.font.Font('KarmaFuture.ttf',30)
text_1 = font.render("A Hero's Journey", True, (242, 168, 54))
text_1_rect = text_1.get_rect()
text_1_rect.center = (640, 256)

state = "Game Over"
text_2 = font.render(f"{state}", True, (242, 168, 54))
text_2_rect = text_2.get_rect()
text_2_rect.center = (640, 256)

instructions = small_font.render("Click Space to Play", True, (121,84,57))
instructions_rect = (320, 320)

instructions_1 = smaller_font.render("Find coins! Gain points! Defeat enemies! Good luck!", True, (121,84,57))
instructions_1_rect = instructions_1.get_rect()
instructions_1_rect.center = (640, 450)
                                     
throw_sound = pygame.mixer.Sound('sfx_throw.ogg')
hurt_sound = pygame.mixer.Sound('sfx_hurt.ogg')
jump_sound = pygame.mixer.Sound('sfx_jump.ogg')
coin_sound = pygame.mixer.Sound('sfx_coin.ogg')
gem_sound = pygame.mixer.Sound('sfx_gem.ogg')
#pygame.mixer.Sound.play(jump_sound) plays the sound

scene_1 = ['....................',
           '....................',
           '...PPCPPP...........',
           '....................',
           '.................PP.',
           '.............P......',
           '.......PP...........',
           '....................',
           '....................',
           'GGGGGGGGGGGGGGGGGGGGGG',
           ]

scene_2 = ['....................',
           '....................',
           '.......PP...PBP.....',
           '...................P',
           '....................',
           '...CP...............',
           '..............PP....',
           '....................',
           '....................',
           'GGGGGG...GGGGGGGGG..GG'
           ]
scene_3 = ['....................',
           '....................',
           '....................',
           '........PP..........',
           '.C..............PP..',
           '....................',
           '....................',
           '...GGGG....GG........',
           '..G..........G......',
           'GG......PP....GGGGGGGG'
           ]
scene_4 = ['....................',
           '..............PCPP..',
           '....................',
           '.......PB..........',
           '....................',
           '..PC................',
           '..............PPPP..',
           '....................',
           '...........PPP......',
           'GGGGGGGGGGGGGGGGGGGGGG'
           ]

scene_5 = ['....................',
           '..................W.',
           '..................F.',
           '..................R.',
           '..............P...R.',
           '.........PP.......R.',
           '....PPC...........R.',
           '..................R.',
           '..................R.',
           'GGGGGGGGGGGGGGGGGGGGGG'
           ]


    
           