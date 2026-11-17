import pygame

# pygame setup
pygame.init()
skærm = pygame.display.set_mode((1280, 720))
clock = pygame.time.Clock()
kør = True
start_sang = r"C:\Users\seb08\Downloads\The Dark Night (Suspense Background Music Suspenseful background music).mp3"
music = pygame.mixer.music

#Kodestart

music.load(start_sang)
music.play(-1)

skærm.fill("black")

while kør:
    tick_tæller = pygame.time.get_ticks()

    print(tick_tæller)

    if tick_tæller >= 5000:
        skærm.fill("green")
        music.pause()
    if tick_tæller >= 10000:
        skærm.fill("purple")
        music.unpause()
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            kør = False

    # flip() the display to put your work on screen
    pygame.display.flip()

    clock.tick(60)  # limits FPS to 60

pygame.quit()