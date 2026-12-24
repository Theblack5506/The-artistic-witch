import pygame as pg
from math import sin, pi
from .colors import BLUE, GOLD, RED, VIOLET, WHITE, tint
from .glow import glow
from .particles import burst
from utils.helpers import text


def draw(s, battle):
    for shot in battle.shots:
        x = shot.x
        y = 342
        d = 1 - 2 * shot.owner
        t = shot.age
        if shot.name == "Lightning":
            pts = [
                (x - d * j * 10, y + sin(j * 91 + int(t * 32)) * 17) for j in range(26)
            ]
            pg.draw.lines(s, VIOLET, False, pts, 7)
            pg.draw.lines(s, WHITE, False, pts, 2)
            for j in (4, 9, 16):
                pg.draw.line(s, VIOLET, pts[j], (pts[j][0] - d * 48, 285 + j * 6), 2)
            glow(s, (x, y), 64, VIOLET)
        else:
            for j in range(3):
                pts = [
                    (
                        x - d * i * 4,
                        y + sin(i * 0.2 + j * 2 - t * 17) * 24 * sin(pi * i / 48),
                    )
                    for i in range(49)
                ]
                pg.draw.lines(s, (RED, GOLD, GOLD)[j], False, pts, 2 + j)
            glow(s, (x, y), 116, GOLD)
            for i in range(44):
                q = (i * 0.618 + t * 1.4) % 1
                pg.draw.circle(
                    s, tint(GOLD, 1 - q), (x - d * 190 * q, y + sin(i * 77) * q * 43), 2
                )
            for r, col in [(21, RED), (17, GOLD), (12, WHITE)]:
                pg.draw.circle(s, col, (x, y), r)
    for start, x, msg, name in battle.effects:
        z = battle.t - start
        col = BLUE if "BLOCK" in msg else GOLD if name == "Fireball" else VIOLET
        burst(s, x, 342, z, col)
        text(s, msg, x, 223 - 50 * z, 26, tint(WHITE, 1 - z * 0.95))
