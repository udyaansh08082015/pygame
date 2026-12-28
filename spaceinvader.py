import pygame 
import random
import math

pygame.init()

screen = pygame.display.set_mode((800,500))
pygame.display.set_caption("Space Invader")

clock = pygame.time.Clock()

background = pygame.image.load("galaxy.jpg")
background = pygame.transform.scale(background, (800,500))

playerimg = pygame.image.load("rocket.jpg")
playerimg = pygame.transform.scale(playerimg, (64, 64))

enemyimg = pygame.image.load("ufo.png")
enemyimg = pygame.transform.scale(enemyimg, (50, 50))

fireimg = pygame.image.load("fire.png")
fireimg = pygame.transform.scale(fireimg, (16,32))

icon = pygame.image.load("ufo.png")
icon = pygame.transform.scale(icon, (32,32))
pygame.display.set_icon(icon)

playerx = 370
playery = 420
speed = 5

enemyx = []
enemyy = []
enemy_speed = []

for i in range(5):
    enemyx.append(random.randint(0, 750))
    enemyy.append(random.randint(50, 150))
    enemy_speed.append(3)

bulletx = 0
bullety = 420
bullet_speed = 8
bullet_state = "ready"

score = 0
text = pygame.font.Font("Arial", 32)

Game_over = False


