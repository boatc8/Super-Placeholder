import pygame
from pygame.locals import *
import sys

pygame.init()

res = (pygame.display.get_desktop_sizes()[0])
input("Proceed with current resolution:"  + str(res) + "?(y/n) ")

w = pygame.display.set_mode((500,500))
pygame.display.set_caption("Pygame Project")

image = pygame.image.load("assets/textures/rev.jpg")

run = True
while run:
    pygame.time.delay(60)

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            run = False

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_ESCAPE:
                run = False

    pygame.display.update()

pygame.quit()
sys.exit()