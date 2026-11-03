
#Importer packages
import pygame
import numpy as np
#Pygame konstanter som "fullscreen" osv.
from pygame.locals import *

#Når man erobrer et land skal det farve som ladet man erobrer har blive samme farve som ens eget.

#Klargøre alle modules som er tilhængende
pygame.init()

#Sætter skærm størrelse
screen = pygame.display.set_mode((1500,800))

#Siger pygame skal loade en billede fra denne projekt:
pic = pygame.image.load("Borders.jpg").convert()
pic2 = pygame.image.load("map2.jpg").convert()

maph, mapb =2000,2000
pic=pygame.transform.scale(pic,(maph,mapb))
pic2=pygame.transform.scale(pic2,(maph,mapb))

mapx, mapy=-250,0

billedeylok=-150
billedexlok=0

#Definerer on_click som at være lig med klik kommando fra pygame
on_click = pygame.mouse.get_pressed()

highlight = None

#Laver en funktion med parameter event
def coldet(event):
    global highlight

    x = event.pos[0] - mapx
    y = event.pos[1] - billedeylok

    if 0 <= x < maph and 0 <= y < mapb:
        colour = pic.get_at((x, y))

        pixels = pygame.surfarray.array3d(pic)

        mask = (
                (pixels[:, :, 0] == colour.r) &
                (pixels[:, :, 1] == colour.g) &
                (pixels[:, :, 2] == colour.b)
        )

        highlight = pygame.Surface(pic.get_size(), pygame.SRCALPHA)
        highlight_pixels = pygame.surfarray.pixels3d(highlight)
        highlight_pixels[mask] = (255, 255, 0)
        del highlight_pixels

        alpha = pygame.surfarray.pixels_alpha(highlight)
        alpha[mask] = 120
        del alpha


def down():
    global billedeylok
    billedeylok-=200

def up():
    global billedeylok

    billedeylok+=200

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN:
            coldet(event)

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_DOWN:
                down()

            if event.key == pygame.K_UP:
                up()



    screen.fill((0, 0, 0))
    screen.blit(pic, (mapx, billedeylok))
    screen.blit(pic2, (mapx, billedeylok))

    if highlight:
        screen.blit(highlight, (mapx, billedeylok))

    pygame.display.flip()

pygame.quit()


