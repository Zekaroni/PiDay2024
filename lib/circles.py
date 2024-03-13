from Models.Pendulum import Pendulum
from lib.constants import *

class Circle:
    def __init__(self, center: list, radius: int, colour: tuple|list, angle: int, velocity: int, pendulum_center: tuple|list = PENDULUM_CENTER, line_thickness: int = 5, pendulum_length: int = 2, step_resolution: float = 0.01) -> None:
        self._center = center
        self._pendulum_center = pendulum_center
        self._radius = radius
        self._line_thickness = line_thickness
        self._angle = angle
        self._velocity = velocity
        self._pendulem = Pendulum(angle, velocity, pendulum_length, step_resolution)
        self._colour   = colour
    
    def updatePosition(self) -> None:
        #TODO: Add logic for the movement of the pendulum
        pass