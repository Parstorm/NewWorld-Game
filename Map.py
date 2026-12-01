import pygame
from ProvincesCode import find_all_sea_borders
from Loading_Screen import Loadingscreen
from Colonization_og_province_info_ui import UNMTPUT
from ProvincesCode import color_to_province
import numpy as np
from Economy import Economy
from Lande import lande, landfarver
from Intro_Video import introvideo

#### LOADING TID TEST DEL ####
import time

start = time.perf_counter()

selected_province = None

pic = pygame.image.load("Lo fi map design/MAP FARVER@videospil2.png")

print("Kort indlæsning:", round(time.perf_counter() - start, 3), "sekunder")

start = time.perf_counter()

sea_border_colors = find_all_sea_borders(pic)

print("Havgrænser:", round(time.perf_counter() - start, 3), "sekunder")
####

#### SSOT ####
pygame.init()

# Initialiser font modul og opret en tekst font for alt tekst i spillet
pygame.font.init()
font = pygame.font.SysFont("Arial", 24, bold=True)

Screenbredde = 1500
Screenhojde = 800

Havetsfarve = (255, 255, 255)


screen = pygame.display.set_mode((Screenbredde, Screenhojde))


introvideo(screen, "DDU_video_intro.mp4")



# Sæt klokken op til at styre FPS (60 FPS)
clock = pygame.time.Clock()

### 2. INITIALISER ØKONOMI OG PLAYER PROVINCES ###
player_economy = Economy()
player_provinces = []  # Liste til de provinser spilleren ejer

# Opret et custom event til vores tick-system (hvert 5. sekund = 5000 ms)
ECONOMY_TICK = pygame.USEREVENT + 1
pygame.time.set_timer(ECONOMY_TICK, 5000)

print(f"Start Treasury: {player_economy.treasury} coins.")


### LOADING ###

loading_screen = Loadingscreen()

screen.blit(Loadingscreen().image, screen.fill((0, 0, 0)))
pygame.display.flip()

#######

### FLERE SSOT DEFINTIONER OG BILLED IMPORTERTING SAMT SKALERING ###

pic = pygame.image.load("Lo fi map design/MAP FARVER@videospil2.png").convert()
pic2 = pygame.image.load("Map final breddere grænser@videospil2.png").convert()

maph = 2400
mapb = 1800

pic = pygame.transform.scale(pic, (mapb, maph))
pic2 = pygame.transform.scale(pic2, (mapb, maph))
pic3=pic2.copy()

map_x = -250
map_y = -150

uncolonized_button = UNMTPUT()

########

### Colour_detector ###

def coldet(event):
    global selected_province
    x = event.pos[0] - map_x
    y = event.pos[1] - map_y

    if 0 <= x < pic2.get_width() and 0 <= y < pic2.get_height():
        farve = tuple(pic.get_at((x, y))[:3])

        # Slår farven op i vores ordbog fra Province.py
        clicked_province = color_to_province.get(farve)

        if clicked_province:
            selected_province = clicked_province  # Gemmer den provins der blev klikket på!
            print(f"Valgt provins: {selected_province.name}")

            print(f"Navn: {clicked_province.name}")
            print(f"Ressource: {clicked_province.resource}")
            print(f"Befolkning: {clicked_province.population}")
            print(f"Farve (RGB): {clicked_province.color}")
            print(f"Colonized: {clicked_province.colonized}")

            if clicked_province.colonized == False:
                print("Ukoloniseret provins!")

                selected_province=clicked_province
                uncolonized_button.show = True

            else:
                print("Provinsen er allerede koloniseret!")

                uncolonized_button.show = False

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

###colonization

player_country = lande["Denmark"]

COLONIZATION_COST = 500  # Fast pris for at kolonisere


def colonize_province():
    global selected_province

    print("Colonization function started")

    if selected_province is None:
        print("ERROR: No province selected!")
        return

    print("Selected province:", selected_province.name)

    if selected_province.colonized:
        print("Province already colonized!")
        return

    # 1. Tjek om spilleren har nok penge i statskassen
    if player_economy.treasury < COLONIZATION_COST:
        print(
            f"IKKE NOK PENGE! Det koster {COLONIZATION_COST} coins at kolonisere, men du har kun {player_economy.treasury}.")
        # Her kan du evt. vise en besked på skærmen til spilleren i fremtiden
        return

    # 2. Træk pengene fra statskassen
    player_economy.treasury -= COLONIZATION_COST
    print(f"Betalt {COLONIZATION_COST} coins. Ny statskasse: {player_economy.treasury} coins.")

    # Colonize province
    selected_province.colonized = True

    # Give province to player's country
    player_country.tilfoej_provins(selected_province)

    # 3. Tilføj til player_provinces, så den begynder at generere indtægt ved ticks
    if selected_province not in player_provinces:
        player_provinces.append(selected_province)

    selected_province.owner = player_country.navn

    print("Province ownership updated!")

    # Recolor province
    original_pixels = pygame.surfarray.array3d(pic)
    display_pixels = pygame.surfarray.pixels3d(pic3)

    mask = np.all(
        original_pixels == selected_province.color,
        axis=2
    )

    print("Pixels found:", np.count_nonzero(mask))

    display_pixels[mask] = player_country.farve

    del display_pixels

    print("Province recolored!")

    # Hide UI
    uncolonized_button.show = False

    selected_province = None

    print("Colonization completed!")

## Rykke billedet funktioner ##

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

#####

#### Loading ####

Loading = True


##### Main loop ####

running = True
while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False



        # Lyt efter vores economy tick event hvert 5. sekund
        if event.type == ECONOMY_TICK:
            earned = player_economy.process_tick(player_provinces)
            print(f"--- TICK (5 seconds passed) ---")
            print(f"Income {len(player_provinces)} provinces: {earned} $.")
            print(f"New Treasury: {player_economy.treasury} $.")

        if event.type == pygame.MOUSEBUTTONDOWN:
            if uncolonized_button.show and uncolonized_button.rect2.collidepoint(event.pos):
                print("COLONIZE BUTTON PRESSED!")
                colonize_province()

            elif uncolonized_button.show and uncolonized_button.rect3.collidepoint(event.pos):
                print("CLOSE BUTTON PRESSED!")
                uncolonized_button.show = False
                selected_province = None

            else:
                coldet(event)

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_DOWN: down()
            if event.key == pygame.K_UP: up()
            if event.key == pygame.K_RIGHT: hojre()
            if event.key == pygame.K_LEFT: venstre()

    screen.fill((0, 0, 0))
    screen.blit(Loadingscreen().image, screen.fill((0, 0, 0)))
    screen.blit(pic3, (map_x, map_y))

    if uncolonized_button.show:
        screen.blit(uncolonized_button.image2, uncolonized_button.rect2)
        screen.blit(uncolonized_button.image, uncolonized_button.rect)
        screen.blit(uncolonized_button.image3, uncolonized_button.rect3)

    # 2.Tegn top UI-bjælken (hvis du har defineret uncolonized_button eller et samlet UI-objekt)
    screen.blit(uncolonized_button.image_bjaelke, uncolonized_button.rect_bjaelke)

    # 3. Render og tegn statskasse-teksten oven på pengetaske-ikonet i bjælken
    # Justér koordinaterne (f.eks. x=70, y=15) så teksten rammer rigtigt ud for pengetasken på dit billede
    treasury_text = font.render(f"{player_economy.treasury} $", True, (0, 0, 0))  # Sort tekst
    screen.blit(treasury_text, (70, 15))


    pygame.display.flip()

    # Begræns spillet til stabilt 60 FPS
    clock.tick(60)

pygame.quit()