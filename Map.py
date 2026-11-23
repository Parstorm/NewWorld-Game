#Importer packages
import pygame
import numpy as np
#Pygame konstanter som "fullscreen" osv.
from pygame.locals import *

# Klargøre alle modules som er tilhængende
pygame.init()

#SSOT for display størrelse:

Screenbredde=1500
Screenhojde=800

#gør klar til fps
clock = pygame.time.Clock()

# Sætter skærm størrelse
screen = pygame.display.set_mode((Screenbredde, Screenhojde))

# Siger pygame skal loade to billeder fra dette projekt:
pic = pygame.image.load("MAP FARVER@videospil2.png").convert()
pic2 = pygame.image.load("Map final breddere grænser@videospil2.png").convert()

print("Pic størrelse:", pic.get_size())
print("Pic2 størrelse:", pic2.get_size())

# Gør begge billeder 3200x6000 store
maph = 4800
mapb = 3200
pic = pygame.transform.scale(pic, (mapb, maph))
pic2 = pygame.transform.scale(pic2, (mapb, maph))

# Kortets start position
map_x = -250
map_y = -150


# Definerer on_click som at være lig med klik kommando fra pygame
on_click = pygame.mouse.get_pressed()

# Laver en dictionary af alle stater og deres tilhørende farve (nu som tuples)

pixel_array = pygame.surfarray.array3d(pic).transpose(1, 0, 2)

pixel_colors = pixel_array.reshape(-1, 3)



# Laver en funktion med parameter event
def coldet(event):
    # Finder musens position på billedet (ikke bare på skærmen)
    x = event.pos[0] - map_x
    y = event.pos[1] - map_y

    # Tjekker at man klikker inde på billedet
    if 0 <= x < pic2.get_width() and 0 <= y < pic2.get_height():
        # Hent pixelens farve
        farve = tuple(pic.get_at((x, y))[:3])

        print("Farve:", farve)

        # Her kan du senere sammenligne med dine tile-farver

    else:
        print("Du klikker udenfor")


# Rykker billedet op og ned

# Flyt kortet ned
def down():
    global map_y
    map_y -= 200

    if map_y < -(maph - Screenhojde):
        map_y = -(maph - Screenhojde)


# Flyt kortet op
def up():
    global map_y
    map_y += 200

    if map_y > 0:
        map_y = 0

# Flyt kortet til højre
def hojre():
    global map_x
    map_x -= 200

    if map_x < -(mapb - Screenbredde):
        map_x = -(mapb - Screenbredde)


# Flyt kortet til venstre
def venstre():
    global map_x
    map_x += 200

    if map_x > 0:
        map_x = 0



# Skal senere vise info om en tile
def infobox():
    pass


# Main loop: kører spillet indtil man lukker det
running = True
while running:
    # Tjekker alle ting der sker (klik, taster osv.)
    for event in pygame.event.get():
        # Lukker spillet
        if event.type == pygame.QUIT:
            running = False

        # Museklik: tjek hvilken tile man klikkede på
        if event.type == pygame.MOUSEBUTTONDOWN:
            coldet(event)

        # Piletaster: ryk kortet op eller ned
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_DOWN:
                down()

            if event.key == pygame.K_UP:
                up()

            if event.key == pygame.K_RIGHT:
                hojre()

            if event.key == pygame.K_LEFT:
                venstre()

    # Tegner baggrund og begge billeder
    screen.fill((0, 0, 0))
    screen.blit(pic, (map_x, map_y))
    screen.blit(pic2, (map_x, map_y))

    # Opdaterer skærmen
    pygame.display.flip()

    clock.tick(60)

pygame.quit()