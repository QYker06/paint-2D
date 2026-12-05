import pygame
pygame.init()
screen = pygame.display.set_mode((800, 800))
pygame.display.set_caption("my paint")
run = True
red = 0
x = 0
y = 0
while run:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_q:
                red += 10
                if red >= 255:
                    red = 0

            if event.key == pygame.K_e:
                red -= 10
                if red <= 0:
                    red = 0

            if event.key == pygame.K_s:
                y += 20
                if y >= 800:
                    y = 800

            if event.key == pygame.K_d:
                x += 20
                if x >= 800:
                    x = 800


            if event.key == pygame.K_a:
                x -= 20
                if x <= 0:
                    x = 0

            if event.key == pygame.K_w:
                y -= 20
                if y <= 0:
                    y = 0



    screen.fill((red, 0, 0))

    pygame.draw.rect(screen, (0, 223, 40), (x, y, 100, 100))
    pygame.display.update()



pygame.quit() 