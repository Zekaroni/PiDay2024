import math
import time

class Pendulum:
    def __init__(self, initial_angle_degrees=0, initial_angular_velocity=0, pendulum_length_meters=2, time_step_resolution_seconds=0.01):
        self._gravity = 9.8 #consider moving gravity out as a constant?
        self._dt = time_step_resolution_seconds
        self._length = pendulum_length_meters
        self._angle = math.radians(initial_angle_degrees)
        self._velocity = math.radians(initial_angular_velocity)
        self._start_time = time.time()
        self._steps = [{"angle": self._angle, "velocity": self._velocity}]

    @property
    def time_elapsed(self):
        return time.time() - self._start_time
    
    @property
    def angle(self):
        return self.angle_at_time(self.time_elapsed)
    
    def angle_at_time(self, seconds):
        step_index = int(seconds // self._dt)
        while(len(self._steps) - 1 < step_index):
            self.__step()
        return self._steps[step_index]

    def __step(self):
        total_steps_calculated = len(self._steps)
        last_step = self._steps[total_steps_calculated - 1]

        # http://star-www.dur.ac.uk/~tt/MSc/Lecture3.pdf
        new_velocity = last_step["velocity"] - (last_step["angle"] * self._gravity / self._length) * self._dt
        new_step = {
            "angle": last_step["angle"] + new_velocity * self._dt,
            "velocity": new_velocity
        }

        self._steps.append(new_step)
