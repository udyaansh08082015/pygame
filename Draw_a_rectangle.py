import pygame
pygame.init()
screen = pygame.display.set_mode((500, 300))
done = False

while not done:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True

    pygame.draw.rect(screen, (0, 125, 255), pygame.Rect(30, 60, 60, 30))

    pygame.display.flip()