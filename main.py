import pygame
pygame.init()
screen = pygame.display.set_mode((600, 800))
pygame.display.set_caption("my paint")
run = True 
while run:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_w:
                print("hello")








pygame.quit() 