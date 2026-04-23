from snake_directory.models.board import Position


class Fruit:
    def __init__(self, position: Position):
        self.position = position
        self.is_active = True
        self.pulse_offset = 0

    def deactivate(self):
        self.is_active = False

    def activate(self):
        self.is_active = True

    def update_pulse(self, delta_ms: int):
        self.pulse_offset = (self.pulse_offset + delta_ms) % 360