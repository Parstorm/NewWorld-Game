import pygame
from ProvincesCode import color_to_province  # Importerer opslaget med farver


pygame.init()

Screenbredde = 1500
Screenhojde = 800

Havetsfarve=(255, 255, 255)

screen = pygame.display.set_mode((Screenbredde, Screenhojde))

pic = pygame.image.load("MAP FARVER@videospil2.png").convert()
pic2 = pygame.image.load("Map final breddere grænser@videospil2.png").convert()

maph = 4800
mapb = 3200
pic = pygame.transform.scale(pic, (mapb, maph))
pic2 = pygame.transform.scale(pic2, (mapb, maph))

map_x = -250
map_y = -150


# Funktion der tjekker farven ved klik og finder provinsen
def coldet(event):
    x = event.pos[0] - map_x
    y = event.pos[1] - map_y

    if 0 <= x < pic2.get_width() and 0 <= y < pic2.get_height():
        farve = tuple(pic.get_at((x, y))[:3])

        # Slår farven op i vores ordbog fra Province.py
        clicked_province = color_to_province.get(farve)

        if clicked_province:
            print(f"Navn: {clicked_province.name}")
            print(f"Ressource: {clicked_province.resource}")
            print(f"Befolkning: {clicked_province.population}")
            print(f"Farve (RGB): {clicked_province.color}")
            print(f"Colonized: {clicked_province.colonized}")

            if clicked_province.graenserhavet:
                print("Havn")
            else:
                print("Ingen Hav")




        elif farve == (255, 255, 100) or farve == (100, 60, 60):
            print("Bjergkæder kan ikke koloniseres. Det er for koldt!")

        else:
            print(f"Ingen provins knyttet til farven: {farve}")
    else:
        print("Du klikker udenfor")


# flytte funktioner
def down():
    global map_y
    map_y -= 200
    if map_y < -(maph - Screenhojde): map_y = -(maph - Screenhojde)


def up():
    global map_y
    map_y += 200
    if map_y > 0: map_y = 0


def hojre():
    global map_x
    map_x -= 200
    if map_x < -(mapb - Screenbredde): map_x = -(mapb - Screenbredde)


def venstre():
    global map_x
    map_x += 200
    if map_x > 0: map_x = 0


# Main loop
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN:
            coldet(event)

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_DOWN: down()
            if event.key == pygame.K_UP: up()
            if event.key == pygame.K_RIGHT: hojre()
            if event.key == pygame.K_LEFT: venstre()

    screen.fill((0, 0, 0))
    screen.blit(pic, (map_x, map_y))
    screen.blit(pic2, (map_x, map_y))

    pygame.display.flip()

pygame.quit()