#<Script Title/function>

#Pygame Imports
import pygame
from pygame.locals import *
import sys
import random

#other imports

#variables

#classes

#methods

#pygame init

pygame.init()

w = pygame.display.set_mode((500,500))
pygame.display.set_caption("Pygame Project")

#images

image_raw1 = pygame.image.load("assets/textures/don't ask.jpg").convert()
image1 = pygame.transform.scale(image_raw1,(50,50))
image_raw2 = pygame.image.load("assets/textures/rev.jpg").convert()
image2 = pygame.transform.scale(image_raw2,(50,50))
image_raw3 = pygame.image.load("assets/textures/shrek placeholder.jpg").convert()
image3 = pygame.transform.scale(image_raw3,(50,50))
image_raw4 = pygame.image.load("assets/textures/very smart kid.webp").convert()
image4 = pygame.transform.scale(image_raw4,(50,50))
backgroundlist = [image1,image2,image3,image4]

tiles = []
for y in range(10):
    for x in range(10):
        tiles.append(tuple([random.choice(backgroundlist),(x*50,y*50)]))

#loop init

run = True
while run:
    pygame.time.delay(60)

    #game loop
    w.blits(tiles)

            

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