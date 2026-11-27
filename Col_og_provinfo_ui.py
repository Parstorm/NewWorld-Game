import pygame

#Denne fil fordeles i dele:



#1 - Selve mekanismen

#KOLONISATION
#if colonizerequest==True
#    selected_tile



#UI TIL TILES TRYK
class UNMTPUT(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.image.load("UI naar man trykker på uncolonized tile.png")
        self.rect = self.image.get_rect()
        self.rect.topleft = (100, 200)

        self.image2=pygame.image.load("COLONIZEKNAP.png")
        self.rect2 = self.image2.get_rect()
        self.rect2.topleft = (100, 200)

def UNCOL_tileinfoboks(event, sprite):
    if event.click == pygame.MOUSEBUTTONDOWN:
        if event.button == 1:
            if sprite.rect.collidepoint(event.pos):
                print("Sprite clicked!")

#2 - Regler



#3 -

#Man kan kun kolonisere en tile der grænser havet.
#Man kan kun kolonisere tiles man har grænser med


