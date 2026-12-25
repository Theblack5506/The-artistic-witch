from collections import deque
from config import settings as cfg
from math import dist


class Gesture:
    def __init__(self):
        self.recent = deque(maxlen=5)
        self.points = []
        self.state = "IDLE"
        self.until = 0

    def update(self, p, t):
        if t < self.until:
            return
        if not self.points:
            self.state = "IDLE"
            self.recent.append(p)
            if dist(p, self.recent[0]) >= cfg["start"]:
                self.points = list(self.recent)
                self.recent.clear()
                self.start = self.last = t
                self.anchor = p
                self.state = "DRAWING"
            return
        # A trembling hand can keep adding samples forever. Only meaningful
        # displacement should restart the end-of-stroke timer.
        if dist(p, self.anchor) >= cfg["start"]:
            self.anchor = p
            self.last = t
        if dist(p, self.points[-1]) >= cfg["spacing"]:
            self.points.append(p)
        if t - self.last >= cfg["still"] or t - self.start >= cfg["duration"]:
            self.state = "FINISHED"
            result = self.points
            self.points = []
            self.until = t + 0.22
            return result
