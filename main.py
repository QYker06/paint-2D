import pygame
pygame.init()
screen = pygame.display.set_mode((600, 800))
pygame.display.set_caption("my paint")
run = True
red = 0
while run:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_w:
                print("hello")

            if event.key == pygame.K_q:
                red += 10
                if red >= 255:
                    red = 0

            if event.key == pygame.K_e:
                red -= 10
                if red <= 0:
                    red = 0


    screen.fill((red, 0, 0))


    pygame.display.update()






pygame.quit() 