import pygame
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