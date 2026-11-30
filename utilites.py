import pygame
pygame.init()

def quit_game():
    pygame.quit()
    exit(0)
    
character_sheet = pygame.image.load('spritesheet-characters-default.png')

enemy_sheet = pygame.image.load('spritesheet-enemies-default.png')
tilemap = pygame.image.load('spritesheet-tiles-default.png')

font = pygame.font.Font('KarmaFuture.ttf', 100)
small_font = pygame.font.Font('KarmaFuture.ttf', 60)
text_1 = font.render("A Hero's Journey", True, (242, 168, 54))
text_1_rect = text_1.get_rect()
text_1_rect.center = (640, 256)

text_2 = font.render("Game Over", True, (242, 168, 54))
text_2_rect = text_2.get_rect()
text_2_rect.center = (640, 256)


#sound = pygame.mixer.Sound('')
#pygame.mixer.Sound.play(sound)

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
           '....................',
           '....................',
           '....................',
           '..............P.....',
           '.........PP.........',
           '....PPC.............',
           '....................',
           '....................',
           'GGGGGGGGGGGGGGGGGGGGGG'
           ]


    
           