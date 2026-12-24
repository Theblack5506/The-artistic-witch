from math import sin, cos, pi
import pygame as pg
from .colors import WHITE
from .glow import glow


def seal(s, x, y, r, t, col, k=1):
    if r < 2:
        return

    def point(v, f=1):
        return x + cos(v) * r * f * k, y + sin(v) * r * f

    for f in (0.64, 0.91, 1):
        pg.draw.ellipse(s, col, (x - r * f * k, y - r * f, 2 * r * f * k, 2 * r * f), 2)
    for i in range(24):
        v = i * pi / 12 + t
        pg.draw.line(s, col, point(v, 0.96), point(v, 1.09 if i % 3 else 1.16), 2)
        if not i % 4:
            pg.draw.aaline(s, col, point(-v, 0.9), point(-v + 2 * pi / 3, 0.9))
            pg.draw.circle(s, WHITE, point(v, 1.13), 2)
    glow(s, (x, y), 80, col)
