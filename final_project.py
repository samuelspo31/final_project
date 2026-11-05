import pygame
pygame.init()

screen = pygame.display.set_mode((1280, 640))

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
             
    screen.fill((68,216,242))
    screen.blit(intro_text,(intro_text_rect))
    pygame.display.flip()
pygame.quit()
    