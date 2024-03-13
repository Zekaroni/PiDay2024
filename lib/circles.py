from Models.Pendulum import Pendulum

class Circle:
    def __init__(self, center: list, radius: int, colour: tuple|list, angle: int, velocity: int, line_thickness: int = 5) -> None:
        self._center = center
        self._radius = radius
        self._line_thickness = line_thickness
        self._pendulem = Pendulum()
        self._colour   = colour
        self._angle = angle
        self._velocity = velocity
        