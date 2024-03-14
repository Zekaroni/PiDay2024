import math
import time

class Pendulum:
    def __init__(self, initial_angle_degrees=0, initial_angular_velocity=0, pendulum_length_pixels=100, time_step_resolution_seconds=0.01, damping_factor=0):
        self._gravity = 980 # 9.8 x 100 to compensate for pixels to meters
        self._dt = time_step_resolution_seconds
        self._length = pendulum_length_pixels
        self._angle = math.radians(initial_angle_degrees)
        self._velocity = math.radians(initial_angular_velocity)
        self._start_time = time.time()
        self._steps = [{"angle": self._angle, "velocity": self._velocity}]
        self._damping_factor = damping_factor
        self._time = 0

    @property
    def time_elapsed(self):
        return self._time
    
    @property
    def length(self):
        return self._length
    
    @property
    def angle(self):
        return self.get_angle_at_time(self.time_elapsed)
    
    @property
    def velocity(self):
        return self.get_velocity_at_time(self.time_elapsed)
    
    def get_angle_at_time(self, seconds):
        return self.get_state_at_time(seconds)["angle"]
    
    def get_velocity_at_time(self, seconds):
        return self.get_state_at_time(seconds)["velocity"]
    
    def get_state_at_time(self, seconds):
        step_index = int(seconds // self._dt)
        while(len(self._steps) <= step_index):
            self.__step()
        return self._steps[step_index]

    def __step(self):
        total_steps_calculated = len(self._steps)
        last_step = self._steps[total_steps_calculated - 1]

        # http://star-www.dur.ac.uk/~tt/MSc/Lecture3.pdf
        new_velocity = last_step["velocity"] - (last_step["angle"] * self._gravity / self._length + self._damping_factor * last_step["velocity"]) * self._dt
        new_step = {
            "angle": last_step["angle"] + new_velocity * self._dt,
            "velocity": new_velocity
        }

        self._steps.append(new_step)

if __name__ == "__main__":
    test_pendulum = Pendulum(initial_angle_degrees=60, time_step_resolution_seconds=0.02)

    # print angle and velocity in degrees for 100 steps at 50 steps per second
    for i in range(100):
        step = test_pendulum.get_state_at_time(i * 0.02)
        print(f'Angle: {math.degrees(step["angle"])}, Velocity: {math.degrees(step["velocity"])}')

    # consider drawing a graph for a more intuitive representation of model?
