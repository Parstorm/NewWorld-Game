
#Importer packages
#Pygame
import pygame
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

mapx, mapy=0,0

billedeylok=-150

#Indsætter billedet ind på skærmen med en størrelse på 2000x2000, og siger at den skal starte i top venstre hjørne.
screen.blit(pygame.transform.scale(pic, (2000,2000)), (0,billedeylok))
screen.blit(pygame.transform.scale(pic2, (2000,2000)), (0,billedeylok))

#Definerer on_click som at være lig med klik kommando fra pygame
on_click = pygame.mouse.get_pressed()


#Laver en funktion med parameter event
def coldet(event):
    x=event.pos[0] - mapx
    y=event.pos[1] - mapy
    if 0<=x<pic2.get_width() and 0<=y<pic2.get_height():
        farve = pic.get_at((x, y))
        print("Farve:", farve)

    else: print("Du klikker udenfor")

def down():
    global billedeylok
    billedeylok-=50

def up():
    global billedeylok

    billedeylok+=50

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

    pygame.display.flip()

pygame.quit()


