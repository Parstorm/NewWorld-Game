import random
import pygame
import numpy as np

Screenbredde = 1500
Screenhojde = 800


pic=pygame.image.load("MAP FARVER@videospil2.png")


BASE_POPULATION = 1000
graenserhavet = set()


class Province():
    def __init__(self, name, color):
        self.name = name
        self.color = color
        self.resource = self.random_resource_generator()
        self.population = BASE_POPULATION
        self.colonized = False
        self.graenserhavet = getgraenserhavet(pic, color)

    def random_resource_generator(self):
        resource_list = ["Guld", "Træ", "Kul", "Korn", "Husdyr", "Sten"]
        return random.choice(resource_list)

province_colors = {
    "Alaska": (50, 50, 50),
    "North Yukon": (55, 55, 55),
    "South Yukon": (60, 60, 60),
    "Inuit": (10, 10, 10),
    "Manitoba": (100, 80, 60),
    "British Colombia": (100, 90, 90),
    "Cascadian Range": (100, 60, 60),
    "Alberta": (100, 90, 60),
    "Ontario North": (130, 140, 110),
    "Ontario South": (130, 140, 120),
    "Quebec": (175, 120, 60),
    "Toronto": (175, 160, 60),
    "Labrador": (130, 140, 100),
    "New Brunswick": (173, 172, 132),
    "Ohio": (175, 120, 32),
    "New York": (175, 31, 32),
    "Virginia": (255, 31, 32),
    "Appalachian Range": (100, 60, 60),
    "Florida": (100, 140, 100),
    "North Mississippi": (110, 140, 100),
    "Texas": (100, 120, 100),
    "Montana": (100, 110, 100),
    "Nevada": (100, 100, 100),
    "California": (100, 90, 100),
    "Baja California": (130, 140, 150),
    "North Mexico": (100, 130, 100),
    "South Mexico": (130, 140, 170),
    "Yucatan": (130, 160, 170),
    "Panama": (175, 10, 74),
    "Peru": (175, 110, 74),
    "Amazonas": (175, 70, 74),
    "Maracaibo": (175, 90, 74),
    "Guyana": (175, 60, 74),
    "Belem": (175, 255, 10),
    "Planalto Central": (175, 255, 74),
    "Brasilia": (175, 255, 110),
    "Salvador": (175, 255, 30),
    "Rio De Janeiro": (175, 255, 70),
    "Rio Grande Do Sul": (175, 255, 150),
    "Rio De La Plata": (175, 255, 170),
    "Chile": (175, 255, 200),
    "Patagonia": (255, 255, 100)
}

def getgraenserhavet(pic, province_color):
    pixels = pygame.surfarray.array3d(pic)

    # Find alle hav-pixels
    hav_pixels = np.all(pixels == [255, 255, 255], axis=2)

    # Find alle pixels, der tilhører denne provins
    province_pixels = np.all(pixels == province_color, axis=2)

    # Undersøg om provinsen har hav ved en af sine fire sider
    graenser = (
        np.any(province_pixels[1:, :] & hav_pixels[:-1, :]) or
        np.any(province_pixels[:-1, :] & hav_pixels[1:, :]) or
        np.any(province_pixels[:, 1:] & hav_pixels[:, :-1]) or
        np.any(province_pixels[:, :-1] & hav_pixels[:, 1:])
    )

    return graenser

provinces_list = []
color_to_province = {}  # Hoved-ordbog til at slå op med RGB-farve



def add_province(name):
    color = province_colors.get(name, (255, 255, 255))

    #Tilføjer det der sker når man trykker på en stat man ikke kan kolonisere.

    if color == (255, 255, 100) or color == (100, 60, 60):
        return

    prov = Province(name, color)
    provinces_list.append(prov)
    color_to_province[color] = prov # Gemmer objektet med farven som nøgle for ordbog

# Tilføjer alle provinser
names = [
    "Alaska", "North Yukon", "South Yukon", "Inuit", "Manitoba", "British Colombia",
    "Cascadian Range", "Alberta", "Ontario North", "Ontario South", "Quebec", "Toronto",
    "Labrador", "New Brunswick", "Ohio", "New York", "Virginia", "Appalachian Range",
    "Florida", "North Mississippi", "Texas", "Montana", "Nevada", "California",
    "Baja California", "North Mexico", "South Mexico", "Yucatan", "Panama", "Peru",
    "Amazonas", "Maracaibo", "Guyana", "Belem", "Planalto Central", "Brasilia",
    "Salvador", "Rio De Janeiro", "Rio Grande Do Sul", "Rio De La Plata", "Chile", "Patagonia"
]

for name in names:
    add_province(name)
