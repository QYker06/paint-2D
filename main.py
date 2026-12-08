import pygame
pygame.init()
screen = pygame.display.set_mode((800, 800))
pygame.display.set_caption("my paint")
run = True
red = 0
x = 0
y = 0
circle = True
while run:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_p:
                circle = not True
                
        if event.type == pygame.MOUSEBUTTONDOWN:
            x, y = event.pos
            pygame.draw.rect(screen, (0, 223, 40), (x, y, 10, 10))

    
    pygame.display.update()



pygame.quit() 