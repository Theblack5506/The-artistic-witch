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
        if self.pos is not None and t - self.last > settings["loss"]:
            pending = self.gesture.points
            self.pos = self.previous = None
            self.raw.clear()
            self.trail.clear()
            self.gesture = Gesture()
            self.gesture.state = "TRACKING_LOST"
            self.speed = 0
            self.direction = (0, 0)
            self.area = 0
            if pending:
                self.gesture.until = t + 0.22
                return self.classify(pending, t)
        target = self.raw[-1] if self.raw else None
        if self.previous and target:
            # Extrapolate briefly across dropped frames without adding fake points.
            lead = min(1.5, (t - self.last) / self.interval, 60 / max(1, dist(self.direction, (0, 0))))
            target = tuple(x + lead * v for x, v in zip(target, self.direction))
        p, area, self.labels = select(mask, target, self.area, settings["jump"])
        if p is None:
            if self.pos is None and t >= self.gesture.until:
                self.gesture.state = "TRACKING_LOST"
            return
        self.area = area
        self.interval = max(0.001, t - self.last)
        self.raw.append(p)
        self.previous = self.pos
        self.pos = p
        if self.previous:
            # Average small jitters but follow fast corners with minimal delay.
            alpha = 2 / (cal["smooth"] + 1)
            weight = min(1, dist(p, self.previous) / 18)
            alpha += weight * (1 - alpha)
            self.pos = tuple(round(x + alpha * (y - x)) for x, y in zip(self.previous, p))
        if self.previous:
            self.direction = tuple(a - b for a, b in zip(self.pos, self.previous))
            self.speed = dist(self.pos, self.previous) / max(0.001, t - self.last)
        self.last = t
        self.trail.append((t, self.pos))
        points = self.gesture.update(self.pos, t)
        if points:
            return self.classify(points, t)

    def classify(self, points, t):
        self.gesture.state = "RECOGNIZING"
        self.result = recognize(points)
        self.finished = t
        self.gesture.state = "COOLDOWN"
        return self.result.spell or "Unknown gesture"
