from collections import deque
from typing import List
from snake_game.models.direction import Direction


class DirectionQueue:
    def __init__(self, maxlen: int = 3):
        self.queue: deque = deque(maxlen=maxlen)

    def push(self, direction: Direction):
        if not self.queue or self.queue[-1] != direction:
            self.queue.append(direction)

    def get_next(self) -> Direction | None:
        if self.queue:
            return self.queue.popleft()
        return None

    def peek(self) -> Direction | None:
        if self.queue:
            return self.queue[0]
        return None

    def clear(self):
        self.queue.clear()

    def is_empty(self) -> bool:
        return len(self.queue) == 0