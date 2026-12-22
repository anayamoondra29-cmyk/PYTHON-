import pygame

pygame.init()

screen = pygame.display.set_mode((800,500))

bg=pygame.image.load("PYGAME/flowers.jpg")
bg=pygame.transform.scale(bg,(100,100))
running=True
while running:

    for event in pygame.event.get():
        if event.type ==pygame.QUIT:
            running=False
    screen.blit(bg,(400,500))
    pygame.display.update()
pygame.quit()

