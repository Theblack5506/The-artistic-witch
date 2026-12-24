import numpy as np
from collections import deque
from math import dist
from config import cal, settings
from .components import select
from .trajectory import Gesture
from .recognition import recognize


class Tracker:
    def __init__(self):
        self.gesture = Gesture()
        self.raw = deque(maxlen=80)
        self.trail = deque(maxlen=80)
        self.pos = self.previous = None
        self.last = -100
        self.area = 0
        self.labels = np.zeros((1, 1), np.int32)
        self.speed = 0
        self.direction = (0, 0)
        self.result = None
        self.finished = -100

    def update(self, mask, t):
        if t - self.last > settings["loss"]:
            self.pos = None
            self.raw.clear()
            self.trail.clear()
            self.gesture = Gesture()
            self.gesture.state = "TRACKING_LOST"
            self.speed = 0
            self.direction = (0, 0)
        p, self.area, self.labels = select(mask, self.pos)
        if not p or (self.pos and dist(p, self.pos) > settings["jump"]):
            return
        self.raw.append(p)
        self.previous = self.pos
        self.pos = tuple(map(int, np.mean(list(self.raw)[-cal["smooth"] :], axis=0)))
        if self.previous:
            self.direction = tuple(a - b for a, b in zip(self.pos, self.previous))
            self.speed = dist(self.pos, self.previous) / max(0.001, t - self.last)
        self.last = t
        self.trail.append((t, self.pos))
        points = self.gesture.update(self.pos, t)
        if points:
            self.gesture.state = "RECOGNIZING"
            self.result = recognize(points)
            self.finished = t
            self.gesture.state = "COOLDOWN"
            return self.result.spell or "Unknown gesture"
