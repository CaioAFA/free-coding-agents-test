import random


class ScreenShake:
    def __init__(self, intensity: float = 10.0, decay: float = 0.9):
        self.intensity = intensity
        self.decay = decay
        self.current_intensity = 0.0
        self.offset_x = 0
        self.offset_y = 0

    def trigger(self, intensity: float = 10.0):
        self.current_intensity = intensity

    def update(self):
        if self.current_intensity > 0.5:
            self.offset_x = random.uniform(-self.current_intensity, self.current_intensity)
            self.offset_y = random.uniform(-self.current_intensity, self.current_intensity)
            self.current_intensity *= self.decay
        else:
            self.offset_x = 0
            self.offset_y = 0
            self.current_intensity = 0

    @property
    def is_shaking(self) -> bool:
        return self.current_intensity > 0