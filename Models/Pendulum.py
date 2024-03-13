import math
import time

class Pendulum:
    def __init__(self, initial_angle_degrees=0, initial_velocity=0, pendulum_length=2, time_step_resolution=0.01):
        self._gravity = 9.8 #consider moving gravity out as a constant?
        self._dt = time_step_resolution
        self._length = pendulum_length
        self._angle = math.radians(initial_angle_degrees)
        self._velocity = initial_velocity
        self._start_time = time.time()
    