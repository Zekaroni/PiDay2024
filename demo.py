import pygame
from lib.pencil import Pencil
from lib.circles import Circle
from lib.colours import Colours

pygame.init()
screen = pygame.display.set_mode((0,0), pygame.FULLSCREEN, pygame.SRCALPHA)
width, height = screen.get_size()
FRAMERATE = 60
pygame.display.set_caption("Circles Demo")

pencil = Pencil(screen, Colours.BLACK)

pendulum_position = [width//2, height//2]

clock = pygame.time.Clock()
gaming = True # hehe gaming

resolution = 1/FRAMERATE

circles = [
    Circle(
        radius                       = 50,
        colour                       = Colours.BLUE,
        pendulum_center              = pendulum_position,
        initial_angle_degrees        = -90,
        initial_angular_velocity     = 20,
        pendulum_length_pixels       = 300,
        time_step_resolution_seconds = resolution,
        damping_factor               = 0.1
    ),
    Circle(
        radius                       = 50,
        colour                       = Colours.GREEN,
        pendulum_center              = pendulum_position,
        initial_angle_degrees        = -30,
        initial_angular_velocity     = 200,
        pendulum_length_pixels       = 300,
        time_step_resolution_seconds = resolution,
        damping_factor               = 0.1
    ),
    Circle(
        radius                       = 50,
        colour                       = Colours.RED,
        pendulum_center              = pendulum_position,
        initial_angle_degrees        = 0,
        initial_angular_velocity     = 30,
        pendulum_length_pixels       = 300,
        time_step_resolution_seconds = resolution,
        damping_factor               = 0.1
    ),
    Circle(
        radius                       = 50,
        colour                       = Colours.YELLOW,
        pendulum_center              = pendulum_position,
        initial_angle_degrees        = 40,
        initial_angular_velocity     = 50,
        pendulum_length_pixels       = 300,
        time_step_resolution_seconds = resolution,
        damping_factor               = 0.1
    ),
]

while gaming:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            gaming = False
    screen.fill(Colours.BLACK) # "Flushes" the current frame 🚽 (😂)

    collided = []
    for circle in circles:
        pencil.drawCircle(circle)  
        check = circle.checkForCollision(circles, collided)
        if check:
            collided.append(check)
        circle._time+=0.05

    pygame.display.flip()
    clock.tick(FRAMERATE)

pygame.quit()
exit()
