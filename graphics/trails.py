import pygame as pg
from .colors import tint, WHITE
from .glow import glow


def draw(s, tracker, rect, scale, color, t):
    def map_point(p):
        return rect.x + p[0] * scale, rect.y + p[1] * scale

    prev = None
    for stamp, p in tracker.trail:
        strength = 1 - (t - stamp) / 1.15
        if strength <= 0:
            continue
        point = map_point(p)
        if prev:
            pg.draw.line(s, tint(color, strength), prev, point, 3)
        prev = point
    if tracker.pos and t - tracker.last < 0.22:
        point = map_point(tracker.pos)
        glow(s, point, 24, color)
        pg.draw.circle(s, WHITE, point, 4)
        pg.draw.circle(s, color, point, 9, 2)
