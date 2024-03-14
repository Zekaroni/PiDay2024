import math
from Models.Pendulum import Pendulum

class Circle(Pendulum):
    def __init__(self, radius: int, colour: tuple|list, pendulum_center: tuple|list, line_thickness: int = 5, initial_angle_degrees: int = 0, initial_angular_velocity: int = 0, pendulum_length_pixels: int = 200, time_step_resolution_seconds: float = 0.01, damping_factor: float = 0) -> None:
        super().__init__(initial_angle_degrees, initial_angular_velocity, pendulum_length_pixels, time_step_resolution_seconds, damping_factor)
        self._pendulum_center = pendulum_center
        self._radius = radius
        self._line_thickness = line_thickness
        self._colour   = colour
        self._center = self._calculate_center()

    @property
    def _latest_angle(self):
        return self._steps[len(self._steps) - 1]["angle"]

    def _calculate_center(self):
        return (
            self.pendulum_center[0] + self.length * math.sin(self.angle), #x
            self.pendulum_center[1] + self.length * math.cos(self.angle)  #y
        )
    
    def checkForCollision(self, circles: list, collided: list, deadzone: int = 5):
        circles = list(circles)
        if self in circles:
            circles.remove(self)
            for circle in circles:
                if not [self, circle] in collided:
                    distance = ((self._center[0] - circle._center[0])**2 + (self._center[1] - circle._center[1])**2)**0.5
                    if distance <= self._radius + circle._radius + deadzone:
                        self_velocity  = self._steps[-1]["velocity"]
                        self._steps[-1]["velocity"] = circle._steps[-1]["velocity"]
                        circle._steps[-1]["velocity"] = self_velocity
                        return [circle, self]
        return False


    @property
    def center(self):
        if(self._latest_angle == self.angle): return self._center
        self._center = self._calculate_center()
        return self._center
    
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
