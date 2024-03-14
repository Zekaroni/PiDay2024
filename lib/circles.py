import math
from Models.Pendulum import Pendulum

class Circle(Pendulum):
    def __init__(self, radius: int, colour: tuple|list, pendulum_center: tuple|list, line_thickness: int = 5, initial_angle_degrees: int = 0, initial_angular_velocity: int = 0, pendulum_length_meters: int = 2, time_step_resolution_seconds: float = 0.01) -> None:
        super().__init__(initial_angle_degrees, initial_angular_velocity, pendulum_length_meters, time_step_resolution_seconds)
        self._pendulum_center = pendulum_center
        self._radius = radius
        self._line_thickness = line_thickness
        self._colour   = colour

    @property
    def center(self):
        return [
            self.length * math.sin(self.angle), #x
            self.length * math.cos(self.angle)  #y
        ]
    
    @property
    def pendulum_center(self):
        return self._pendulum_center
    
    @property
    def radius(self):
        return self._radius
    
    @property
    def line_thickness(self):
        return self._line_thickness
    
    @property
    def colour(self):
        return self._colour
