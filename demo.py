import pygame
from lib.pencil import Pencil
from lib.circles import Circle
from lib.colours import Colours

pygame.init()
screen = pygame.display.set_mode((0,0), pygame.FULLSCREEN, pygame.SRCALPHA)
width, height = screen.get_size()
pygame.display.set_caption("Circles Demo")

pencil = Pencil(screen, Colours.BLACK)

pendulum_position = [width//2, height//8]

clock = pygame.time.Clock()
gaming = True # hehe gaming

circles = []

circles.append(Circle(50,Colours.BLUE, pendulum_position, initial_angle_degrees=40, initial_angular_velocity=20))
circles.append(Circle(60,Colours.GREEN, pendulum_position, initial_angle_degrees=-20, initial_angular_velocity=200, pendulum_length_pixels=500))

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
