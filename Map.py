import pygame
from ProvincesCode import find_all_sea_borders
from Loading_Screen import Loadingscreen
from Colonization_og_province_info_ui import UNMTPUT
from ProvincesCode import color_to_province
import numpy as np
from Economy import Economy
from Lande import lande, landfarver
from Intro_Video import introvideo
from Colonization_og_province_info_ui import EventUI
import random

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

#INTRO VIDEO SPILLES MED DENNE
# introvideo(screen, "DDU_video_intro.mp4")

# Sæt klokken op til at styre FPS (60 FPS)
clock = pygame.time.Clock()

### 2. INITIALISER ØKONOMI OG PLAYER PROVINCES ###
player_economy = Economy()
player_provinces = []  # Liste til de provinser spilleren ejer

# Udregn samlet befolkning
total_population = sum(province.population for province in player_provinces)

# Tæl hvor mange af hver ressource spilleren ejer
resource_counts = {}
for province in player_provinces:
    res = province.resource
    resource_counts[res] = resource_counts.get(res, 0) + 1

event_ui = EventUI()

def draw_text_multiline(surface, text, font, color, rect, line_spacing=5):
    #Funktion til at bryde tekst op i flere linjer, så den passer på papiret
    words = text.split(' ')
    lines = []
    current_line = ""

    for word in words:
        test_line = current_line + word + " "
        if font.size(test_line)[0] < rect.width - 40:  # 40 pixels margin
            current_line = test_line
        else:
            lines.append(current_line)
            current_line = word + " "
    lines.append(current_line)

    y = rect.y + 40  # Start-y med lidt top-margin
    for line in lines:
        text_surface = font.render(line, True, color)
        surface.blit(text_surface, (rect.x + 30, y))  # 30 pixels venstre-margin
        y += font.get_height() + line_spacing

# Opret et custom event til vores tick-system (hvert 5. sekund = 5000 ms)
ECONOMY_TICK = pygame.USEREVENT + 1
pygame.time.set_timer(ECONOMY_TICK, 3000)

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

        elif farve == (100, 60, 60):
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

    # Tjek om spilleren nu har erobret alle provinser (40 stk)
    if len(player_provinces) >= 39:
        global game_won
        game_won = True
        print("SEJER! Alle provinser er koloniseret!")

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

game_won = False

running = True
while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False



        # Lyt efter vores economy tick event hvert 5. sekund og giver en chance for et event opstår
        if event.type == ECONOMY_TICK:
            earned = player_economy.process_tick(player_provinces)
            print(f"--- TICK (5 seconds passed) ---")
            print(f"Income {len(player_provinces)} provinces: {earned} $.")
            print(f"New Treasury: {player_economy.treasury} $.")

            # 10% chance for at et event dukker op, hvis der ikke allerede er et åbent
            if not event_ui.show and random.random() < 0.10:
                event_ui.show = True
                print("ET EVENT ER OPSTÅET!")

        if event.type == pygame.MOUSEBUTTONDOWN:
            if event_ui.show:
                if event_ui.rect_knap1.collidepoint(event.pos):
                    print("Valg 1 valgt!")
                    player_economy.treasury += 100  # Eksempel på effekt
                    event_ui.show = False
                elif event_ui.rect_knap2.collidepoint(event.pos):
                    print("Valg 2 valgt!")
                    event_ui.show = False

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
            if event.key == pygame.K_e:
                event_ui.show = True
            if game_won and event.key == pygame.K_ESCAPE:
                running = False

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

    # 1. Tegn top UI-bjælken
    screen.blit(uncolonized_button.image_bjaelke, uncolonized_button.rect_bjaelke)

    # 2. Statskasse (pengetaske-ikonet)
    treasury_text = font.render(f"{player_economy.treasury} $", True, (0, 0, 0))
    screen.blit(treasury_text, (70, 15))

    # 3. Samlet befolkning (menneske-ikonet) - Tilpasset X-koordinat ud fra dit billede
    total_population = sum(p.population for p in player_provinces)
    pop_text = font.render(str(total_population), True, (0, 0, 0))
    screen.blit(pop_text, (300, 15))

    # 4. Ressourcer (Kvæg, Korn, Kul, Guld, Træ osv.)
    # Vi henter mængden for hver ressource (sætter 0 hvis spilleren ikke ejer nogen af typen endnu)
    res_counts = {}
    for p in player_provinces:
        res_counts[p.resource] = res_counts.get(p.resource, 0) + 1

    livestock_text = font.render(str(res_counts.get("Livestock", 0)), True, (0, 0, 0))
    grain_text = font.render(str(res_counts.get("Grain", 0)), True, (0, 0, 0))
    coal_text = font.render(str(res_counts.get("Coal", 0)), True, (0, 0, 0))
    gold_text = font.render(str(res_counts.get("Gold", 0)), True, (0, 0, 0))
    timber_text = font.render(str(res_counts.get("Timber", 0)), True, (0, 0, 0))

    # Tegn ressourcetallene på skærmen (Du skal justere X-koordinaterne [f.eks. 450, 580 osv.]
    # , så de passer præcis med ikonerne på dit UI_Bjaelke.png billede)
    screen.blit(livestock_text, (550, 15))
    screen.blit(grain_text, (680, 15))
    screen.blit(coal_text, (850, 15))
    screen.blit(gold_text, (1020, 15))
    screen.blit(timber_text, (1200, 15))

    # INDTEGN EVENT

    if event_ui.show:
        # Tegn papiret
        screen.blit(event_ui.image_papir, event_ui.rect_papir)

        # Skriv selve event-teksten ovenpå papiret
        event_beskrivelse = "Guldfeber! En gruppe eventyrere har fundet guld i modne provinser. Markedet boomer, men inflationen truer."
        draw_text_multiline(screen, event_beskrivelse, font, (50, 40, 30), event_ui.rect_papir)

        # Tegn knapperne
        screen.blit(event_ui.image_knap1, event_ui.rect_knap1)
        screen.blit(event_ui.image_knap2, event_ui.rect_knap2)

        # Skriv tekst PÅ knapperne
        knap1_tekst = font.render("Beskat guldet (+100 $)", True, (255, 255, 255))
        knap2_tekst = font.render("Ignorer hændeselsen", True, (255, 255, 255))

        # Placer teksten midt på knapperne
        screen.blit(knap1_tekst, (event_ui.rect_knap1.x + 20, event_ui.rect_knap1.y + 15))
        screen.blit(knap2_tekst, (event_ui.rect_knap2.x + 20, event_ui.rect_knap2.y + 15))

        # SEJRSSKÆRM

        if game_won:
            # Tegn en mørk baggrund der dækker spillet let
            overlay = pygame.Surface((Screenbredde, Screenhojde))
            overlay.set_alpha(200)  # Gør den let gennemsigtig
            overlay.fill((0, 0, 0))
            screen.blit(overlay, (0, 0))

            # Vis endepapiret i midten (skaleret større)
            end_rect = pygame.Rect(500, 150, 500, 500)
            screen.blit(pygame.transform.scale(event_ui.image_papir, (500, 500)), end_rect)

            # Skriv sejrstekst
            titel_tekst = font.render("GODT KÆMPET HERRE!", True, (150, 30, 30))
            besked_1 = font.render("Du har koloniseret hele kontinentet!", True, (50, 40, 30))
            besked_2 = font.render(f"Tid spillet: {(pygame.time.get_ticks() // 1000) // 60} minutter", True, (50, 40, 30))
            luk_besked = font.render("Tryk ESC for at lukke spillet", True, (100, 100, 100))

            screen.blit(titel_tekst, (end_rect.x + 150, end_rect.y + 80))
            screen.blit(besked_1, (end_rect.x + 60, end_rect.y + 160))
            screen.blit(besked_2, (end_rect.x + 100, end_rect.y + 210))
            screen.blit(luk_besked, (end_rect.x + 100, end_rect.y + 350))

    pygame.display.flip()

    # Begræns spillet til stabilt 60 FPS
    clock.tick(60)

pygame.quit()