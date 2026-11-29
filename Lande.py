import pygame
import numpy as np
#tilføj paramter her når ting som soldater eller penge bliver addet.

class Lande:
    def __init__(self, navn, graenser, landfarve, treasury):
        self.navn = navn
        self.graenser = graenser
        self.farve = landfarve
        self.treasury = treasury

        self.egetstater = []
        self.antal_provinser = 0

    def tilfoej_provins(self, province):
        self.egetstater.append(province)
        self.antal_provinser = len(self.egetstater)


landfarver = {
    "Denmark": (200, 16, 46),
    "Portugal": (4, 106, 56),
    "England": (231, 84, 128),
    "Spain": (246, 181, 17),
    "France": (61, 139, 199),
}

# Automatically create all countries
lande = {}

for navn, farve in landfarver.items():

    lande[navn] = Lande(
        navn,
        [],
        farve,
        1000
    )


### KODE HERUNDER VIRKER IKKE, FIKSER DET MÅSKE I FREMTIDEN IDK ###
"""
lande_liste= []
landeprovinslist=[]

def lande_provinser():
    global landeprovinsliste

    if colonize==True:
        landeprovinsliste.append()


for navn, farve in landfarver.items():
    land = Lande(navn, [], farve, [])
    lande_liste.append(land)

def find_land(navn):
    for land in lande_liste:
        if land.navn == navn:
            return land
    return None"""




