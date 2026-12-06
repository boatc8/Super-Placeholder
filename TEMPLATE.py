#<Script Title/function>

#Pygame Imports
import pygame
from pygame.locals import *
import sys

#other imports

#variables

#classes

#methods

#pygame init

pygame.init()

w = pygame.display.set_mode((1920, 1080), pygame.FULLSCREEN)
pygame.display.set_caption("Pygame Project")

run = True
while run:
    pygame.time.delay(60)

    #game loop

    #blits

    #inputs

    for event in pygame.event.get():

        #quit hotkeys

        if event.type == pygame.QUIT:
            run = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                run = False

        #other inputs
    
    #display update

    pygame.display.update()

#pygame deinit

pygame.quit()
sys.exit()