import pygame
import random

class Province():
    def __init__(self, name, population, color):
        self.name = name
        self.population = population
        self.color = color
        self.resource = self.random_resource_generator()

    def random_resource_generator(self):
        resource_list = ["Guld", "Træ", "Kul", "Korn", "Husdyr", "Sten"]
        return random.choice(resource_list)


provinces_list = []
    provinces_list.append(Province("Alaska", 1000))

    tile02 = Province("North Yukon", "gold", 1000)
    tile03 = Province("South Yukon", "gold", 1000)
    tile04 = Province("Inuit", "gold", 1000)
    tile05 = Province("Manitoba", "gold", 1000)
    tile06 = Province("British Colombia", "gold", 1000)
    tile07 = Province("Cascadian Range", "gold", 1000)
    tile08 = Province("Alberta", "gold", 1000)
    tile09 = Province("Ontario North", "gold", 1000)
    tile10 = Province("Ontario South", "gold", 1000)
    tile11 = Province("Quebec", "gold", 1000)
    tile12 = Province("toronto", "gold", 1000)
    tile13 = Province("Labrador", "gold", 1000)
    tile14 = Province("New Brunswick", "gold", 1000)
    tile15 = Province("Ohio", "gold", 1000)
    tile16 = Province("New York", "gold", 1000)
    tile17 = Province("Virginia", "gold", 1000)
    tile18 = Province("Appalachian Range", "gold", 1000)
    tile19 = Province("Florida", "gold", 1000)
    tile20 = Province("North Mississippi", "gold", 1000)
    tile21 = Province("Texas", "gold", 1000)
    tile22 = Province("Montana", "gold", 1000)
    tile23 = Province("Nevada", "gold", 1000)
    tile24 = Province("California", "gold", 1000)

for prov in provinces_list:
    print(f"Provins: {prov.name} | Ressource: {prov.resource} | Befolkning: {prov.population}")
