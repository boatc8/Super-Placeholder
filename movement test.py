#<Script Title/function>

#Pygame Imports
import pygame
from pygame.locals import *
import sys

import random

#variables

fps = 24
scroll_pos = [0,0]
screen_size = [16,16]
res = [480,480]
center = [i/2 for i in res]

#Keybinds
up_key = pygame.K_UP
down_key = pygame.K_DOWN
right_key = pygame.K_RIGHT
left_key = pygame.K_LEFT

#classes

class tile():
    def __init__(self,id,coord,size):
        self.id = id
        self.coord = coord
        self.size = size
        self.onscreen_pos = ((self.coord[0]-scroll_pos[0])*self.size,(self.coord[1]-scroll_pos[1])*self.size)
    def update(self):
        self.onscreen_pos = ((self.coord[0]-scroll_pos[0])*self.size,(self.coord[1]-scroll_pos[1])*self.size)

#methods

def load_image(url="",scale=(32,32),transparent=False):
    if transparent:
        return(pygame.transform.scale(pygame.image.load(url).convert_alpha(),scale))
    else:
        return(pygame.transform.scale(pygame.image.load(url).convert(),scale))

def draw_tiles(tiles):
    w.blits([(image_urls[i.id],i.onscreen_pos) for i in tiles])

def update_all():
    for i in map:
        i.update()

#pygame init

pygame.init()

w = pygame.display.set_mode(res)
pygame.display.set_caption("Pygame Project")

#images

image_names = ["AbandonedTownRoad.png",
               #"cactuswithflower.png",
               "DirtPathMountain.png",
               #"DoorPrototype.png",
               "RainOverlay.png",
               "RegSand.png",
               "SandyGrass.png",
               "SnowyMountainGround.png",
               #"watermove.png"
               ]

image_urls = [load_image("assets/textures/tiles/"+i,(32,32),False) for i in image_names]

player_image = load_image("assets/textures/placeholders/rev.jpg",(32,32),False)

#map generation

map = []
for y in range(64):
    for x in range(64):
        id = random.choice(range(len(image_urls)))
        map.append(tile(id,(x,y),32))

#loop init

run = True
while run:
    time_delay = 1000//fps
    pygame.time.delay(time_delay)

    #game loop

    w.fill((0,0,0))

    update_all()

    tiles = [i for i in map if i.onscreen_pos[0] < res[0] and i.onscreen_pos[0] >= 0 and i.onscreen_pos[1] < res[1] and i.onscreen_pos[1] >= 0]

    print(scroll_pos)

    #blits

    draw_tiles(tiles)

    w.blit(player_image,[i-16 for i in center])

    #inputs

    for event in pygame.event.get():

        #quit hotkeys

        if event.type == pygame.QUIT:
            run = False

        if event.type == pygame.KEYDOWN:

            #escape quit (changeable)

            if event.key == pygame.K_ESCAPE:
                run = False

            if event.key == up_key:
                if scroll_pos[1] > 1:
                    scroll_pos[1] -= 1

            if event.key == down_key:
                if scroll_pos[1] < 48:
                    scroll_pos[1] += 1

            if event.key == left_key:
                if scroll_pos[0] > 1:
                    scroll_pos[0] -= 1

            if event.key == right_key:
                if scroll_pos[0] < 48:
                    scroll_pos[0] += 1

        #other inputs
    
    #display update

    pygame.display.update()

#pygame deinit

pygame.quit()
sys.exit()