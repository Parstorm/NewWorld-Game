import pygame
import numpy as np
#Denne fil fordeles i dele:


#1 - Selve mekanismen

#KOLONISATION
#if colonizerequest==True
#    selected_tile
maph = 2400
mapb = 1800


#UI TIL TILES TRYK
class UNMTPUT(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()

        self.image = pygame.image.load("Gui elemnter/UI naar man trykker på uncolonized tile.png").convert_alpha()
        self.rect = self.image.get_rect()
        self.rect.topleft = (100, 200)

        self.image2=pygame.image.load("Gui elemnter/COLONIZEKNAP.png").convert_alpha()
        self.image2=pygame.transform.scale(self.image2, (400, 100))
        self.rect2 = self.image2.get_rect()
        self.rect2.topleft = (100, 100)
        self.show = False

        self.image3=pygame.image.load("X for exit knap (TILES UI).png").convert_alpha()
        self.image3=pygame.transform.scale(self.image3, (50, 50))
        self.rect3 = self.image3.get_rect()
        self.rect3.topleft = (100, 50)
        self.show = False

        # Tilføj top UI-bjælke (skift filnavnet til det rigtige hvis det er anderledes)
        self.image_bjaelke = pygame.image.load("Gui elemnter/UI_Bjaelke.png").convert_alpha()
        # Hvis den skal skaleres, kan du gøre det her (f.eks. til skærmens bredde på 1500px):
        self.image_bjaelke = pygame.transform.scale(self.image_bjaelke, (1500, 60))
        self.rect_bjaelke = self.image_bjaelke.get_rect()
        self.rect_bjaelke.topleft = (0, 0)  # Placeres øverst på skærmen


#2 - Regler



#3 -

#Man kan kun kolonisere en tile der grænser havet.
#Man kan kun kolonisere tiles man har grænser med


