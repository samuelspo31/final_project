import pygame
pygame.init()

def quit_game():
    pygame.quit()
    exit(0)
    
character_sheet = pygame.image.load('spritesheet-characters-default.png')

enemy_sheet = pygame.image.load('spritesheet-enemies-default.png')
tilemap = pygame.image.load('spritesheet-tiles-default.png')

font = pygame.font.Font('KarmaFuture.ttf', 100)

text_1 = font.render("A Hero's Journey", True, (242, 168, 54))
text_1_rect = text_1.get_rect()
text_1_rect.center = (640, 256)

text_2 = font.render("Game Over", True, (242, 168, 54))
text_2_rect = text_2.get_rect()
text_2_rect.center = (640, 256)

#score_text = font.render("00000", True, (121, 84, 27))
#score__text_rect = score_text.get_rect()
#score__text_rect.center = (640, 128)
#score = score_text.split(int("00000"))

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
           'GGGGGGGGGGGGGGGGGGGG',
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
           'GGGGGG...GGGGGGGGG..'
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
           'GG......PP....GGGGGG'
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
           'GGGGGGGGGGGGGGGGGGGG'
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
           'GGGGGGGGGGGGGGGGGGGG'
           ]
    
           