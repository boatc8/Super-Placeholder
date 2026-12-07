import pygame
from pygame.locals import *
import sys

pygame.init()

#resolution config

res = list(pygame.display.get_desktop_sizes()[0])

#developer mode

dev_mode = input("\nPress Enter ")

if dev_mode == "d":
    dev_labels = ["x_size: ","y_size: "]
    dev_settings = [500,500]
    print("\nDev Mode")
    for i in range(len(dev_settings)):
        print(dev_labels[i] + str(dev_settings[i]))
    proceed = input("\nProceed with current Settings(y/n)? ")
    if proceed == "n":
        for i in range(len(dev_labels)):
            dev_settings[i] = int(input(dev_labels[i]))
    else:
        res = (dev_settings[:2])

w = pygame.display.set_mode(res)
pygame.display.set_caption("Awaiting Title")

#loop

run = True
while run:
    pygame.time.delay(60)

    #inputs

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            run = False

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_ESCAPE:
                run = False

    pygame.display.update()

pygame.quit()
sys.exit()