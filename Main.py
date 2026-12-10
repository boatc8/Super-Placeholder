import pygame
from pygame.locals import *
import sys

import time

start = time.perf_counter()

pygame.init()

end = time.perf_counter()

#config

res = list(pygame.display.get_desktop_sizes()[0])

#developer mode

dev_mode = input("\nPress Enter ")

if dev_mode == "d":
    stat_labels = ["Pygame init speed: "]
    stats = [end-start]

    dev_labels = ["X size: ","Y size: "]
    dev_settings = [500,500]

    print("\nDev Mode")

    print("Stats")

    for i in range(len(stats)):
            print("\t- "+stat_labels[i] + str(stats[i]))

    print("\nSettings")
    
    for i in range(len(dev_settings)):
        print("\t- "+dev_labels[i] + str(dev_settings[i]))
    
    proceed = input("\nProceed with current Settings(y/n)? ")
    if proceed == "n":
        for i in range(len(dev_labels)):
            dev_settings[i] = int(input(dev_labels[i]))
    else:
        res = (dev_settings[:2])

#window setup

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