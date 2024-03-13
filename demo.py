import pygame
from lib.pencil import Pencil, Colours

pygame.init()
screen = pygame.display.set_mode((0,0), pygame.FULLSCREEN, pygame.SRCALPHA)
width, height = screen.get_size()
pygame.display.set_caption("Circles Demo")

pencil = Pencil(screen, Colours.BLACK)

clock = pygame.time.Clock()
gaming = True # hehe gaming

while gaming:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            gaming = False
    screen.fill(Colours.BLACK) # "Flushes" the current frame 🚽

    pencil.drawCircle(Colours.RED,   (width/2, height/2), 20) # I thought it needed ints for position but I guess not
    pencil.drawCircle(Colours.GREEN, (width/7, height/5), 300)
    pencil.drawCircle(Colours.BLUE,  (width/3, height/7),   130, 13)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
exit()
