#<Script Title/function>

#Pygame Imports
import pygame
from pygame.locals import *
import sys

import random

#variables

fps = 24
speed = 0
frame_delay = 0
scroll_pos = [0,0]
screen_tile_res = [15,10]
screen_res = [720,480]
map_size = [64,64]
player_onscreen_spawn = [7,4]

if screen_res[1]/screen_res[0] < 2/3:
    game_res = [screen_res[1]*3/2,screen_res[1]]
else:
    game_res = [screen_res[0],screen_res[0]*2/3]

tile_size = game_res[0]//screen_tile_res[0]

topleft_buffer = [(screen_res[i]-game_res[i])/2 for i in range(2)]

#classes

class tile():
    def update(self):
        self.onscreen_coord  = ((self.coord[0]-scroll_pos[0]),(self.coord[1]-scroll_pos[1]))
        self.onscreen_pos = [i*self.size for i in self.onscreen_coord]
    def __init__(self,image,coord,size):
        self.image = image 
        self.coord = coord.copy()
        self.size = size
        self.update()

#methods

def load_image(url="",transparent=False,scale=(tile_size,tile_size)):
    if transparent:
        return(pygame.transform.scale(pygame.image.load(url).convert_alpha(),scale))
    else:
        return(pygame.transform.scale(pygame.image.load(url).convert(),scale))

def draw_tiles(tiles):
    w.blits([(i.image,[i.onscreen_pos[j]+topleft_buffer[j] for j in range(2)]) for i in tiles])

def update_all():
    for i in map:
        i.update()
    player.update()

def point_in_rect(point,top_left,bottom_right):
    return(point[0] >= top_left[0] and point[1] >= top_left[1] and point[0] < bottom_right[0] and point[1] < bottom_right[1])

def move_tick(dir):
    global frame_delay

    if frame_delay == 0:
        if dir == "up":
            if player.onscreen_coord[1] == player_onscreen_spawn[1]:
                scroll_pos[1] = max(scroll_pos[1]-1,0)
            player.coord[1] = max(player.coord[1]-1,0)
        elif dir == "down":
            if player.onscreen_coord[1] == player_onscreen_spawn[1]:
                scroll_pos[1] = min(scroll_pos[1]+1,map_size[1]-screen_tile_res[1])
            player.coord[1] = min(player.coord[1]+1,map_size[1]-1)
        elif dir == "left":
            if player.onscreen_coord[0] == player_onscreen_spawn[0]:
                scroll_pos[0] = max(scroll_pos[0]-1,0)
            player.coord[0] = max(player.coord[0]-1,0)
        elif dir == "right":
            if player.onscreen_coord[0] == player_onscreen_spawn[0]:
                scroll_pos[0] = min(scroll_pos[0]+1,map_size[0]-screen_tile_res[0])
            player.coord[0] = min(player.coord[0]+1,map_size[0]-1)
        frame_delay = speed

#Keybinds
up_key = [pygame.K_UP,False]
down_key = [pygame.K_DOWN,False]
right_key = [pygame.K_RIGHT,False]
left_key = [pygame.K_LEFT,False]

#pygame init

pygame.init()

w = pygame.display.set_mode(screen_res)
pygame.display.set_caption("Movement test.py")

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

#player

player_image = load_image("assets/textures/placeholders/rev.jpg")

player = tile(player_image,[7,4],tile_size)

#map generation

map = []
for y in range(map_size[1]):
    for x in range(map_size[0]):
        image = random.choice(image_set)
        map.append(tile(image,[x,y],tile_size))

#loop init

map[-1].image = load_image("assets/textures/CharacterSpriteSheet/WillemDafoeDONOTADDINTOGAME.png")

print(map[-1].image)

run = True
while run:
    time_delay = 1000//fps
    pygame.time.delay(time_delay)

    if frame_delay:
        frame_delay -= 1

    #game loop

    w.fill((0,0,0))

    update_all()

    tiles = [i for i in map if point_in_rect(i.onscreen_coord,[0,0],[15,10])]

    #blits

    draw_tiles(tiles)

    draw_tiles([player])

    #key updates
    if up_key[1]:
        move_tick("up")
    if down_key[1]:
        move_tick("down")
    if left_key[1]:
        move_tick("left")
    if right_key[1]:
        move_tick("right")

    #inputs

    for event in pygame.event.get():

        #quit hotkeys

        if event.type == pygame.QUIT:
            run = False

        if event.type == pygame.KEYDOWN:

            #escape quit (changeable)

            if event.key == pygame.K_ESCAPE:
                run = False

            if event.key == up_key[0]:
                up_key[1] = True

            if event.key == down_key[0]:
                down_key[1] = True

            if event.key == left_key[0]:
                left_key[1] = True

            if event.key == right_key[0]:
                right_key[1] = True

        if event.type == pygame.KEYUP:

            if event.key == up_key[0]:
                up_key[1] = False

            if event.key == down_key[0]:
                down_key[1] = False

            if event.key == left_key[0]:
                left_key[1] = False

            if event.key == right_key[0]:
                right_key[1] = False

        #other inputs
    
    #display update

    pygame.display.update()

#pygame deinit

pygame.quit()
sys.exit()