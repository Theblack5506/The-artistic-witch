from math import cos, sin
import pygame as pg
from .colors import tint


def burst(s, x, y, z, col):
    for i in range(44):
        angle = i * 2.4
        r = (50 + i % 9 * 33) * z

        def pt(h):
            return x + cos(angle) * h, y + sin(angle) * h + 136 * z * z

        pg.draw.line(s, tint(col, 1 - z / 0.85), pt(r), pt(r + 14 * (1 - z)), 2)
    if z < 0.44:
        pg.draw.circle(s, tint(col, 1 - z / 0.44), (x, y), int(14 + z * 246), 2)
