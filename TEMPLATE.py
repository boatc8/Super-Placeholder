#<Script Title/function>
#blah blah blah bleh bleh bleh bluh bluh bluh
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

w = pygame.display.set_mode((500,500), pygame.RESIZEABLE)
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

            #escape quit (changeable)

            if event.key == pygame.K_ESCAPE:
                run = False

            #other key inputs

        #other inputs
    
    #display update

    pygame.display.update()

#pygame deinit

pygame.quit()
sys.exit()