import math
import random

import pygame

pygame.init()
screen = pygame.display.set_mode((800, 500))
pygame.display.set_caption("Space Invader")
background = pygame.image.load("galaxy.jpg")
playerImg = pygame.image.load("rocket.jpg")
enemyImg = pygame.image.load("ufo.png")
font = pygame.font.Font("freesansbold.ttf", 32)


playerX = 370
playerY = 380
playerX_change = 0
playerY_change = 0
score = 0

num_of_enemies = 7
enemyX = []
enemyY = []
for i in range(num_of_enemies):
    enemyX.append(random.randint(0, 736))
    enemyY.append(random.randint(50, 400))


# TODO 2: write def isCollision(x1, y1, x2, y2) that returns True when the distance between
# the two sprites is less than 40. Use math.sqrt((x1 - x2) ** 2 + (y1 - y2) ** 2).


running = True
while running:
    screen.blit(background, (0, 0))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                playerX_change = -5
            if event.key == pygame.K_RIGHT:
                playerX_change = 5
            if event.key == pygame.K_UP:
                playerY_change = -5
            if event.key == pygame.K_DOWN:
                playerY_change = 5
        if event.type == pygame.KEYUP:
            if event.key == pygame.K_LEFT or event.key == pygame.K_RIGHT:
                playerX_change = 0
            if event.key == pygame.K_UP or event.key == pygame.K_DOWN:
                playerY_change = 0

   
    playerX += playerX_change
    playerY += playerY_change
    if playerX <= 0:
        playerX = 0
    elif playerX >= 736:
        playerX = 736
    if playerY <= 0:
        playerY = 0
    elif playerY >= 436:
        playerY = 436

    for i in range(num_of_enemies):
        enemyX[i] += 0.3
        if enemyX[i] <= 0:
            enemyX[i] = 0
        elif enemyX[i] >= 736:
            enemyX[i] = 736

    if  enemyImg.get_rect(topleft=(enemyX[i], enemyY[i])).colliderect(playerImg.get_rect(topleft=(playerX, playerY))):
        running = False

    screen.blit(playerImg, (playerX, playerY))
    screen.blit(font.render("Score : " + str(score), True, (255, 255, 255)), (10, 10))
    pygame.display.update()