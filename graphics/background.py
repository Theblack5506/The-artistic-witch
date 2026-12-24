import pygame as pg, random, math
from functools import lru_cache
from .colors import DARK, WHITE, tint
from .glow import glow


@lru_cache(1)
def sky():
    s = pg.Surface((1280, 720))
    s.fill(DARK)
    rng = random.Random(52)
    for y in range(530):
        pg.draw.line(s, (7 + y // 26, 12 + y // 18, 29 + y // 9), (0, y), (1280, y))
    for _ in range(250):
        pg.draw.circle(
            s,
            tint(WHITE, rng.uniform(0.2, 0.8)),
            (rng.randrange(1280), rng.randrange(510)),
            1,
        )
    glow(s, (640, 311), 240, (43, 56, 119))
    for j in range(3):
        ridge = [
            (x, 335 + j * 59 + 48 * math.sin(x * 0.012 + j) + rng.randrange(-26, 26))
            for x in range(0, 1321, 44)
        ]
        pg.draw.polygon(
            s, (21 - j * 6, 31 - j * 8, 67 - j * 16), [(0, 535), *ridge, (1280, 535)]
        )
    for x in range(-400, 1700, 90):
        pg.draw.line(s, (23, 38, 62), (x, 530), (x * 1.6 - 384, 630))
    for y in (538, 558, 591):
        pg.draw.line(s, (20, 38, 62), (0, y), (1280, y))
    pg.draw.line(s, (78, 157, 233), (0, 530), (1280, 530), 2)
    return s


def draw(s, t):
    s.blit(sky(), (0, 0))
    for i in range(48):
        pg.draw.circle(
            s,
            (75, 127, 174),
            ((173 * i + 9 * math.cos(t + i)) % 1280, 515 - (i * 47 + t * 18) % 365),
            1,
        )
