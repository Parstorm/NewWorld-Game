import pygame
from ProvincesCode import find_all_sea_borders
from Loading_Screen import Loadingscreen
from Colonization_og_province_info_ui import UNMTPUT
from ProvincesCode import color_to_province
import numpy as np
from Economy import Economy
from Byg import process_building_tick, handle_building_keys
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

# Opret et custom event til vores tick-system (hvert 3. sekund = 3000 ms)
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

def is_game_paused():
    # Returnerer True når et event er åbent eller spillet er vundet.
    return event_ui.show or game_won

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

### EVENTS ###

def trigger_random_event():
    global current_event
    current_event = random.choice(EVENTS_LIST)
    event_ui.show = True
    print(f"Nyt event: {current_event['title']}")


def apply_event_choice(choice_key):
    # Kører effekten for choice_1 eller choice_2 på det aktive event.
    if not current_event:
        return

    effect = current_event.get(choice_key)
    if effect:
        effect()

# Konsekvenser af events

def effect_small_gold():
    player_economy.treasury += 100

def effect_pay_festival():
    player_economy.treasury -= 150
    for p in player_provinces:
        p.population += 100


def effect_gain_population():
    for p in player_provinces:
        p.population += 200


def effect_lose_population():
    for p in player_provinces:
        p.population = max(0, p.population - 150)

def effect_war1():
    for p in player_provinces:
        p.population = max(0, p.population - 300)

def effect_war2():
    player_economy.treasury += 500
    for p in player_provinces:
        p.population = max(0, p.population - 800)


EVENTS_LIST = [
    {
        "title": "Gold Rush",
        "text": "Gold rush! Adventurers have discovered gold in your provinces.",
        "btn1": "Tax the gold (+100 $)",
        "btn2": "Ignore the event",
        "choice_1": effect_small_gold,
        "choice_2": None,
    },
    {
        "title": "Harvest Festival",
        "text": "A bountiful harvest has cheered the people, and they demand a grand celebration in the capital.",
        "btn1": "Host a grand festival (-150 $, +100 pop/prov)",
        "btn2": "Save the funds",
        "choice_1": effect_pay_festival,
        "choice_2": None,
    },
    {
        "title": "Outbreak",
        "text": "A mild fever is spreading along trade routes. Quarantine costs money, but spares lives.",
        "btn1": "Enforce quarantine (-100 $)",
        "btn2": "Let it pass (-150 pop/prov)",
        "choice_1": lambda: setattr(player_economy, "treasury", player_economy.treasury - 100),
        "choice_2": effect_lose_population,
    },
    {
        "title": "Settlers",
        "text": "Settlers from neighboring lands are heading toward your provinces hoping for a better life.",
        "btn1": "Welcome them (+200 pop/prov)",
        "btn2": "Hunt them (+100 $)",
        "choice_1": effect_gain_population,
        "choice_2": effect_small_gold,
    },
    {
        "title": "War!",
        "text": "You have gotten into a big skirmish with enemy scouts! Sending the best soldiers minimizes losses, but it neutralizes the sacking income.",
        "btn1": "Send the best soldiers! (-300 pop/prov)",
        "btn2": "Send the new recruits. (-800 pop/prov, 500 $)",
        "choice_1": effect_war1,
        "choice_2": effect_war2,
    },
]

current_event = None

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

        # Lyt efter vores economy tick event og giver en chance for et event opstår
        if event.type == ECONOMY_TICK:
            if is_game_paused():
                continue

            earned = player_economy.process_tick(player_provinces)
            earned += process_building_tick(player_provinces, player_economy)
            print(f"--- TICK ---")
            print(f"Income {len(player_provinces)} provinces: {earned} $.")
            print(f"New Treasury: {player_economy.treasury} $.")

            # 10% chance for at et event dukker op, hvis der ikke allerede er et åbent
            if not event_ui.show and random.random() < 0.10:
                trigger_random_event()

        if event.type == pygame.MOUSEBUTTONDOWN:
            if game_won:
                continue

            if event_ui.show:
                if event_ui.rect_knap1.collidepoint(event.pos):
                    apply_event_choice("choice_1")
                    event_ui.show = False
                    current_event = None
                elif event_ui.rect_knap2.collidepoint(event.pos):
                    apply_event_choice("choice_2")
                    event_ui.show = False
                    current_event = None
                continue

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
            handle_building_keys(event, selected_province, player_economy, player_provinces)
            if event.key == pygame.K_e:
                trigger_random_event()
            if game_won and event.key == pygame.K_ESCAPE:
                running = False

    screen.fill((0, 0, 0))
    screen.blit(Loadingscreen().image, screen.fill((0, 0, 0)))
    screen.blit(pic3, (map_x, map_y))

    if uncolonized_button.show:
        screen.blit(uncolonized_button.image2, uncolonized_button.rect2)
        screen.blit(uncolonized_button.image, uncolonized_button.rect)
        screen.blit(uncolonized_button.image3, uncolonized_button.rect3)

    # Tegn top UI-bjælken
    screen.blit(uncolonized_button.image_bjaelke, uncolonized_button.rect_bjaelke)

    # Statskasse (pengetaske-ikonet)
    treasury_text = font.render(f"{player_economy.treasury} $", True, (0, 0, 0))
    screen.blit(treasury_text, (70, 15))

    # Samlet befolkning (menneske-ikonet) - Tilpasset X-koordinat ud fra dit billede
    total_population = sum(p.population for p in player_provinces)
    pop_text = font.render(str(total_population), True, (0, 0, 0))
    screen.blit(pop_text, (300, 15))

    # Ressourcer (Kvæg, Korn, Kul, Guld, Træ osv.)
    # Vi henter mængden for hver ressource (sætter 0 hvis spilleren ikke ejer nogen af typen endnu)
    res_counts = {}
    for p in player_provinces:
        res_counts[p.resource] = res_counts.get(p.resource, 0) + 1

    livestock_text = font.render(str(res_counts.get("Livestock", 0)), True, (0, 0, 0))
    grain_text = font.render(str(res_counts.get("Grain", 0)), True, (0, 0, 0))
    coal_text = font.render(str(res_counts.get("Coal", 0)), True, (0, 0, 0))
    gold_text = font.render(str(res_counts.get("Gold", 0)), True, (0, 0, 0))
    timber_text = font.render(str(res_counts.get("Timber", 0)), True, (0, 0, 0))

    # Tegn ressourcetallene på skærmen
    screen.blit(livestock_text, (550, 15))
    screen.blit(grain_text, (680, 15))
    screen.blit(coal_text, (850, 15))
    screen.blit(gold_text, (1020, 15))
    screen.blit(timber_text, (1200, 15))

    ### INDTEGN EVENT ###

    if event_ui.show and current_event is not None:
        screen.blit(event_ui.image_papir, event_ui.rect_papir)
        draw_text_multiline(screen, current_event["text"], font, (50, 40, 30), event_ui.rect_papir)

        screen.blit(event_ui.image_knap1, event_ui.rect_knap1)
        screen.blit(event_ui.image_knap2, event_ui.rect_knap2)

        knap1_tekst = font.render(current_event["btn1"], True, (255, 255, 255))
        knap2_tekst = font.render(current_event["btn2"], True, (255, 255, 255))

        screen.blit(knap1_tekst, (event_ui.rect_knap1.x + 20, event_ui.rect_knap1.y + 15))
        screen.blit(knap2_tekst, (event_ui.rect_knap2.x + 20, event_ui.rect_knap2.y + 15))

    ### SEJRSSKÆRM ###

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
        titel_tekst = font.render("Well Fought Sire!", True, (150, 30, 30))
        besked_1 = font.render("You have colonized the whole continent!", True, (50, 40, 30))
        besked_2 = font.render(f"Time played: {(pygame.time.get_ticks() // 1000) // 60} minutes", True, (50, 40, 30))
        luk_besked = font.render("Press ESC to leave the game", True, (100, 100, 100))

        screen.blit(titel_tekst, (end_rect.x + 150, end_rect.y + 80))
        screen.blit(besked_1, (end_rect.x + 60, end_rect.y + 160))
        screen.blit(besked_2, (end_rect.x + 100, end_rect.y + 210))
        screen.blit(luk_besked, (end_rect.x + 100, end_rect.y + 350))

    pygame.display.flip()

    # Begræns spillet til stabilt 60 FPS
    clock.tick(60)

pygame.quit()