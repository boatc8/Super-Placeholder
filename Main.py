import pygame
from pygame.locals import *
import sys

import time

start = time.perf_counter()

pygame.init()

end = time.perf_counter()

#manual var set

screen_tile_res = [15,10]
fps = 60

#changing vars

player_coord = [0,0]

#config

screen_res = list(pygame.display.get_desktop_sizes()[0])

#developer mode

dev_mode = input("\nPress Enter ")

if dev_mode == "d":
    stat_labels = ["Pygame init speed: "]
    stats = [end-start]

    dev_labels = ["X size: ","Y size: ","fps: "]
    dev_settings = [500,500,24]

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

    screen_res = (dev_settings[:2])
    fps = dev_settings[2]

#var calc

if screen_res[1]/screen_res[0] < 2/3:
    game_res = [screen_res[1]*1.5,screen_res[1]]
else:
    game_res = [screen_res[0],int(screen_res[0]*2/3)]

tile_size = game_res[0]//screen_tile_res[0]

topleft_buffer = [(screen_res[i]-game_res[i])/2 for i in range(2)]

fps_mbuffer = int(1000/fps)

#classes

#methods

#window setup

w = pygame.display.set_mode(screen_res)
pygame.display.set_caption("Awaiting Title")

#loop

pygame.draw.rect(w,(255,0,0),topleft_buffer + game_res)

run = True
while run:
    pygame.time.delay(fps_mbuffer)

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