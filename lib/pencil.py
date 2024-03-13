import pygame
import math
from lib.circles import Circle

class Colours:
    # Name :  R   G   B
    RED   = (255,  0,  0)
    GREEN = (  0,255,  0)
    BLUE  = (  0,  0,255)
    BLACK = (  0,  0,  0)

class Pencil:
    def __init__(self, surface: pygame.Surface, background_colour: tuple):
        self.circle_thickness = 5
        self.background_colour  = background_colour
        self._display    = surface
        self._width, self._height = surface.get_size()

    def drawCircle(self, circle: Circle) -> None:
        """
        Draws a circle with a border instead of filled in circle

        Parameters:
            circle: takes in a circle object to be drawn
        """

        # NOTE: I may add some logic to check for a valid thickness, but it may be unnecessary since
        # anything using this thickness should be predetermined

        temp_surface = pygame.Surface(self._display.get_size(), pygame.SRCALPHA)
        temp_surface.set_colorkey((0, 0, 0, 0))

        pygame.draw.circle(
            temp_surface,
            circle._colour,
            circle._center,
            circle._radius
        )
        pygame.draw.circle(
            temp_surface,
            self.background_colour,
            circle._center,
            circle._radius - circle._line_thickness
        )

        self._display.blit(temp_surface, (0, 0))
        self.drawPendulumLine(circle)
    
    def drawPendulumLine(self, circle: Circle) -> None:
        """
        Draws a line from pendulum center to intersecting point on the circle

        Parameters:
            circle: The circle object to draw the line between pendulum and circle
        """
        d_length = math.sqrt( math.pow(circle._pendulum_center[0] - circle._center[0], 2) + math.pow(circle._pendulum_center[1] - circle._center[1], 2))
        point = (
            circle._center[0] + ( circle._pendulum_center[0] - circle._center[0] ) * circle._radius/d_length,
            circle._center[1] + ( circle._pendulum_center[1] - circle._center[1] ) * circle._radius/d_length
        )

        pygame.draw.line(self._display, Colours.RED, circle._pendulum_center, point)