import pygame

class Loadingscreen(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.image.load("Gui elemnter/loadingscreenddu.png")
        self.rect = self.image.get_rect()
