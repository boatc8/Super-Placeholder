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

w = pygame.display.set_mode((500,500))
pygame.display.set_caption("Pygame Project")

#images

image_raw = pygame.image.load("assets/textures/very smart kid.webp").convert()
image = pygame.transform.scale(image_raw,(50,50))
#loop init

run = True
while run:
    pygame.time.delay(60)

    #game loop
    for i in range(10):
        for x in range(10):
            w.blit(image,(50*x,i * 50))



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