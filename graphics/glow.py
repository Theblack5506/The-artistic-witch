from functools import lru_cache
import pygame as pg
from .colors import tint


@lru_cache(180)
def halo(radius, col):
    s = pg.Surface((radius * 2,) * 2)
    for i in range(radius, 0, -1):
        pg.draw.circle(s, tint(col, 0.58 * (1 - i / radius) ** 2), (radius, radius), i)
    return s


def glow(s, p, r, col):
    s.blit(halo(r, col), (p[0] - r, p[1] - r), special_flags=pg.BLEND_ADD)
