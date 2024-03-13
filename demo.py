import pygame
from lib.constants import *
from lib.pencil import Pencil, Colours
from lib.circles import Circle

pygame.init()
screen = pygame.display.set_mode((0,0), pygame.FULLSCREEN, pygame.SRCALPHA)
width, height = screen.get_size()
pygame.display.set_caption("Circles Demo")

pencil = Pencil(screen, Colours.BLACK)

clock = pygame.time.Clock()
gaming = True # hehe gaming

circles = []

circles.append(Circle([width/2, height/2], 20, Colours.BLUE, 60, 20))
circles.append(Circle([width/7, height/5], 300, Colours.GREEN, 60, 20))
circles.append(Circle([width/3, height/7], 120, Colours.BLUE, 60, 20))

while gaming:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            gaming = False
    screen.fill(Colours.BLACK) # "Flushes" the current frame 🚽 (😂)

    for circle in circles:
        pencil.drawCircle(circle)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
exit()
