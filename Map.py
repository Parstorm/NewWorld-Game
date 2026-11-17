#Importer packages
import pygame
import numpy as np
#Pygame konstanter som "fullscreen" osv.
from pygame.locals import *

# Klargøre alle modules som er tilhængende
pygame.init()

# Sætter skærm størrelse
screen = pygame.display.set_mode((1500, 800))

# Siger pygame skal loade to billeder fra dette projekt:
pic = pygame.image.load("Borders png.png").convert()
pic2 = pygame.image.load("borders white image.png").convert()

# Gør begge billeder 2000x2000 store
maph, mapb = 2000, 2000
pic = pygame.transform.scale(pic, (maph, mapb))
pic2 = pygame.transform.scale(pic2, (maph, mapb))

# Kortets start position
mapx, mapy = -250, 0

# Hvor meget billedet er rykket op/ned og til siden
billedeylok = -150
billedexlok = 0

# Definerer on_click som at være lig med klik kommando fra pygame
on_click = pygame.mouse.get_pressed()

# Laver en dictionary af alle stater og deres tilhørende farve (nu som tuples)
tilesdict = {
    "Navn": ["Canada", "Alaska", "Pacific Coast", "East Coast", "Mexico", "Central America",
             "Guyana", "Suriname", "Peru", "Bolivia", "Brazil", "Argentina"],
    "Hex": [(239, 228, 176, 255), (254, 174, 201, 255), (237, 28, 36, 255), (181, 230, 29, 255),
            (185, 122, 87, 255), (136, 0, 21, 255), (255, 127, 39, 255), (34, 177, 76, 255),
            (255, 242, 0, 255), (112, 146, 190, 255), (163, 73, 164, 255), (200, 191, 231, 255)],
}


# Laver en funktion med parameter event
def coldet(event):
    # Finder musens position på billedet (ikke bare på skærmen)
    x = event.pos[0] - mapx
    y = event.pos[1] - billedeylok

    # Tjekker at man klikker inde på billedet
    if 0 <= x < pic2.get_width() and 0 <= y < pic2.get_height():
        # Henter farven på det sted man klikkede
        farve = tuple(pic.get_at((x, y)))

        # Går igennem alle farver og leder efter en der matcher
        for i in range(len(tilesdict["Hex"])):
            if farve == tilesdict["Hex"][i]:
                print("Tile:", tilesdict["Navn"][i])
                return

        # Hvis loopet er færdigt uden match, findes farven ikke
        print("Ingen tile fundet")

    else:
        print("Du klikker udenfor")


# Rykker billedet op og ned
def down():
    global billedeylok
    billedeylok -= 200

    if billedeylok < -(mapb - 800):
        billedeylok = -(mapb - 800)


def up():
    global billedeylok
    billedeylok += 200

    if billedeylok > 0:
        billedeylok = 0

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

    # Tegner baggrund og begge billeder
    screen.fill((0, 0, 0))
    screen.blit(pic, (mapx, billedeylok))
    screen.blit(pic2, (mapx, billedeylok))

    # Opdaterer skærmen
    pygame.display.flip()

pygame.quit()