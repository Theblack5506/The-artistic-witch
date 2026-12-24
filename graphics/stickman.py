import pygame as pg
from math import sin, cos
from .colors import TEAMS, WHITE, GOLD, BLUE
from .animations import joints
from .magic_circle import seal
from .glow import glow
from game.wizard import pose


def draw(s, i, p, t, aim=None, ending=0):
    x = 205 + i * 870
    d = 1 - 2 * i
    cast, hit, shield = pose(p, t)
    col = TEAMS[i] if hit < 0.85 else WHITE
    charge = min(1, (abs(aim[0]) + abs(aim[1])) / 45) if aim else 0
    offset = (aim[0] - 12 * d * charge, aim[1]) if aim else (0, 0)
    neck, tip, hand, elbow = joints(x, d, t, cast, hit, offset, ending)

    def path(*points, width=7):
        pg.draw.lines(s, col, False, points, width)
        for point in points:
            pg.draw.circle(s, col, point, width // 2)

    hip = (x, 434 + max(0, -ending) * 52)
    for side in [-1, 1]:
        foot = x + side * 65
        path(hip, (x + side * 39 + d * 10, 476), (foot, 527), (foot + 16 * d, 527))
    path(hip, neck, elbow, hand)
    a, b = neck
    path(
        neck,
        (a - d * 45 + d * shield * 89, b + 32),
        (a - d * 65 + d * shield * 160, b + 58 - cast * 52),
    )
    h = b - 33
    pg.draw.circle(s, col, (a, h), 34, 6)
    path((a - 50 * d, h - 25), (a + 50 * d, h - 35), width=5)
    path(
        (a - 31 * d, h - 27),
        (a - 26 * d, h - 87 + 3 * sin(t * 3 + d)),
        (a + 31 * d, h - 33),
        width=5,
    )
    pg.draw.line(s, GOLD, hand, tip, 4)
    glow(s, tip, 40, col)
    pg.draw.circle(s, WHITE, tip, 5)
    if aim:
        seal(s, *tip, 22 + charge * 12, t * 2, col)
        for j in range(16):
            angle = t * 3 + j * 2.4
            radius = (j * 17 - t * 52) % 52
            pg.draw.circle(
                s, col, (tip[0] + radius * cos(angle), tip[1] + radius * sin(angle)), 2
            )
    if ending > 0:
        for j in range(35):
            pg.draw.circle(
                s, col, (x + 90 * sin(j * 7), 510 - ((j * 33 + ending * 250) % 314)), 2
            )
    if shield:
        seal(s, x + d * 210, 342, 130 * shield, t * 1.6, BLUE, 0.41)
