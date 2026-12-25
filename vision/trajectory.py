from config import settings as cfg
from math import dist


class Gesture:
    def __init__(self):
        self.origin = None
        self.points = []
        self.state = "IDLE"
        self.until = 0

    def update(self, p, t):
        if t < self.until:
            return
        if not self.points:
            self.state = "IDLE"
            if self.origin is None:
                self.origin = p
            if dist(p, self.origin) >= cfg["start"]:
                self.points = [self.origin, p]
                self.origin = None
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
            return self.finish(t)

    def finish(self, t):
        self.state = "FINISHED"
        result = self.points
        self.points = []
        self.until = t + 0.22
        return result
