import pygame
from lib.pencil import Pencil, Colours

pygame.init()
screen = pygame.display.set_mode((0,0), pygame.FULLSCREEN, pygame.SRCALPHA)
width, height = screen.get_size()
pygame.display.set_caption("Pendulum Drawing")

pencil = Pencil(screen, Colours.BLACK)

clock = pygame.time.Clock()
gaming = True # hehe gaming

while gaming:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            gaming = False
    screen.fill(Colours.BLACK)

    # Add pedulum logic

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
exit()
