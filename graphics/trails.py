import pygame as pg
from math import pi
from config import settings
from .colors import tint, WHITE
from .glow import glow


def draw(s, tracker, rect, scale, color, t):
    def map_point(p):
        return rect.x + p[0] * scale, rect.y + p[1] * scale

    prev = None
    stroke = tracker.gesture.points
    if len(stroke) > 1:
        pg.draw.lines(s, color, False, [map_point(p) for p in stroke], 3)
        pg.draw.circle(s, WHITE, map_point(stroke[0]), 6, 1)
    for stamp, p in (() if stroke else tracker.trail):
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
        if stroke:
            progress = min(1, max(0, (t - tracker.gesture.last) / settings["still"]))
            ring = pg.Rect(0, 0, 30, 30)
            ring.center = point
            if progress > 0:
                pg.draw.arc(s, WHITE, ring, pi / 2, pi / 2 + 2 * pi * progress, 3)
