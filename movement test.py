#<Script Title/function>

#Pygame Imports
import pygame
from pygame.locals import *
import sys
import random

#other imports

#variables

#classes

class tile():
    def __init__(self,id,coord,size):
        self.id = id
        self.coord = coord
        self.x = self.pos[0]
        self.y = self.pos[1]
        self.size = size

#methods

def load_image(url="",scale=(32,32),transparent=False):
    if transparent:
        return(pygame.transform.scale(pygame.image.load(url).convert_alpha(),scale))
    else:
        return(pygame.transform.scale(pygame.image.load(url).convert(),scale))


#pygame init

pygame.init()

w = pygame.display.set_mode((512,512))
pygame.display.set_caption("Pygame Project")

#images

image_names = ["AbandonedTownRoad.png",
               "cactuswithflower.png",
               "DirtPathMountain.png",
               "DoorPrototype.png",
               "RainOverlay.png",
               "RegSand.png",
               "SandyGrass.png",
               "SnowyMountainGround.png",
               "watermove.png"]

image_ids = [load_image("assets/textures/tiles/"+i,(32,32),False) for i in image_names]

#map generation

map = []
for y in range(20):
    for x in range(20):
        id = random.choice(image_ids)
        map.append(tile(id,(x,y),32))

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