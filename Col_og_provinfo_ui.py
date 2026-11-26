import pygame

#Denne fil fordeles i dele:

#1 - Selve mekanismen




class UNMTPUT(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.image.load("UI naar man trykker på uncolonized tile.png")
        self.rect = self.image.get_rect()




#2 - Regler



#3 -

#Man kan kun kolonisere en tile der grænser havet.
#Man kan kun kolonisere tiles man har grænser med


