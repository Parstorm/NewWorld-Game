import pygame
import cv2
import numpy as np
Screenbredde = 1500
Screenhojde = 800


def introvideo(skaerm, videopath):

    global Screenbredde
    global Screenhojde

    screen = pygame.display.set_mode((Screenbredde, Screenhojde))

    cap=cv2.VideoCapture(videopath)

    if not cap.isOpened():
        print("Videoen kan ikke afspilles lil dude")
        return

    clock=pygame.time.Clock()

    fps=cap.get(cv2.CAP_PROP_FPS)

    if fps<=0:
        fps=30

    playing=True

    while playing:
        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                cap.release()
                pygame.quit()
                raise SystemExit

        ret, frame = cap.read()

        if not ret:
            playing =False
            break

        frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        frame = cv2.resize(
            frame,
            (Screenbredde, Screenhojde)
        )

        frame = np.transpose(frame,(1,0,2))

        video_surface=pygame.surfarray.make_surface(frame)

        screen.blit(video_surface,(0,0))

        pygame.display.flip()
        clock.tick(fps)

    cap.release()


