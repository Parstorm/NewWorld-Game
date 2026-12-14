import pygame


BUILDINGS = {
    "Market": {"cost": 250, "income": 10},
    "Harbor": {"cost": 500, "income": 25},  # kan kun bygges ved havet
}


province_buildings = {}


def build(province, building, economy, player_provinces):



    if province not in player_provinces:
        print("Vælg først en af dine egne provinser!")
        return False


    if province.name not in province_buildings:
        province_buildings[province.name] = []
    if building in province_buildings[province.name]:
        print(f"{province.name} har allerede: {building}")
        return False


    if building == "Harbor" and not province.graenserhavet:
        print("En havn kan kun bygges ved havet!")
        return False


    cost = BUILDINGS[building]["cost"]
    if not economy.spend(cost):
        print(f"IKKE NOK PENGE! {building} koster {cost} coins, men du har kun {economy.treasury}.")
        return False

    province_buildings[province.name].append(building)
    print(f"{building} bygget i {province.name}. Ny statskasse: {economy.treasury} coins.")
    return True


def process_building_tick(player_provinces, economy):

    income = 0
    for province in player_provinces:
        for building in province_buildings.get(province.name, []):
            income += BUILDINGS[building]["income"]
    economy.treasury += income
    return income


def handle_building_keys(event, selected_province, economy, player_provinces):


    if event.key == pygame.K_m:
        build(selected_province, "Market", economy, player_provinces)
    if event.key == pygame.K_h:
        build(selected_province, "Harbor", economy, player_provinces)