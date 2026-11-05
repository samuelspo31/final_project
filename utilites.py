import pygame

character_sheet = pygame.image.load('spritesheet-characters-default.png')
enemy_sheet = pygame.image.load('spritesheet-enemies-default.png')
tilemap = pygame.image.load('spritesheet-enemies-default.png')

font = pygame.font.Font('KarmaFuture.ttf', 200)

intro_text = font.render('Welcome To ...', True, (242, 168, 54))
intro_text_rect = intro_text.get_rect()
intro_text.center = (640, 320)