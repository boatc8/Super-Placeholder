import pygame
from pygame.locals import *
import sys

pygame.init()

res = list(pygame.display.get_desktop_sizes()[0])
res_bool = input("Proceed with current resolution:"  + str(res) + "?(y/n) ")
if res_bool == "n":
    res[0] = int(input("Custom x res: "))
    res[1] = int(input("Custom y res: "))

w = pygame.display.set_mode(res)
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