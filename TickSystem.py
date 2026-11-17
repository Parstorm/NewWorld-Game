import pygame

# pygame setup
pygame.init()

skaerm = pygame.display.set_mode((1280, 720))
clock = pygame.time.Clock()
koer = True
start_sang = "The Dark Night.mp3"

music = pygame.mixer.music

#Kodestart

music.load(start_sang)
music.play(-1)

skaerm.fill("black")

while koer:
    tick_taeller = pygame.time.get_ticks()

    if tick_taeller >= 5000:
        skaerm.fill("green")
        music.pause()
    if tick_taeller >= 10000:
        skaerm.fill("purple")
        music.unpause()
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            koer = False

    # flip() display til at putte det på skærmen
    pygame.display.flip()

    clock.tick(60)  # grænse på 60 FPS

skaerm.fill("black")

while koer:
    tick_taeller = pygame.time.get_ticks()

    if tick_taeller >= 5000:
        skaerm.fill("green")
        music.pause()
    if tick_taeller >= 10000:
        skaerm.fill("purple")
        music.unpause()
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            kor = False

    pygame.display.flip()

    clock.tick(60)

pygame.quit()