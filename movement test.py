#<Script Title/function>

#Pygame Imports
import pygame
from pygame.locals import *
import sys

import random

#variables

fps = 24
scroll_pos = [0,0]
screen_tile_res = [15,10]
screen_res = [720,720]
map_size = [64,64]

if screen_res[1]/screen_res[0] < 2/3:
    game_res = [screen_res[1]*3/2,screen_res[1]]
else:
    game_res = [screen_res[0],screen_res[0]*2/3]

tile_size = game_res[0]/screen_tile_res[0]

#Keybinds
up_key = pygame.K_UP
down_key = pygame.K_DOWN
right_key = pygame.K_RIGHT
left_key = pygame.K_LEFT

#classes

class tile():
    def update(self):
        self.onscreen_coord  = ((self.coord[0]-scroll_pos[0]),(self.coord[1]-scroll_pos[1]))
        self.onscreen_pos = [i*self.size for i in self.onscreen_coord]
    def __init__(self,image,coord,size):
        self.image= image 
        self.coord = coord
        self.size = size
        self.update()

#methods

def load_image(url="",scale=(tile_size,tile_size),transparent=False):
    if transparent:
        return(pygame.transform.scale(pygame.image.load(url).convert_alpha(),scale))
    else:
        return(pygame.transform.scale(pygame.image.load(url).convert(),scale))

def draw_tiles(tiles):
    w.blits([(i.image,i.onscreen_pos) for i in tiles])

def update_all():
    for i in map:
        i.update()

def point_in_rect(point,top_left,bottom_right):
    return(point[0] >= top_left[0] and point[1] >= top_left[1] and point[0] < bottom_right[0] and point[1] < bottom_right[1])

#pygame init

pygame.init()

w = pygame.display.set_mode(screen_res)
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

image_set = [load_image("assets/textures/tiles/"+i) for i in image_names]

player_image = load_image("assets/textures/placeholders/rev.jpg")

player = tile(player_image,(7,5),tile_size)

#map generation

map = []
for y in range(map_size[1]):
    for x in range(map_size[0]):
        image = random.choice(image_set)
        map.append(tile(image,(x,y),tile_size))

#loop init

run = True
while run:
    time_delay = 1000//fps
    pygame.time.delay(time_delay)

    #game loop

    w.fill((0,0,0))

    update_all()

    tiles = [i for i in map if point_in_rect(i.onscreen_coord,[0,0],[15,10])]

    #blits

    draw_tiles(tiles)

    draw_tiles([player])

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
                if scroll_pos[1] >= 1:
                    scroll_pos[1] -= 1

            if event.key == down_key:
                if scroll_pos[1] < ():
                    scroll_pos[1] += 1

            if event.key == left_key:
                if scroll_pos[0] >= 1:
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