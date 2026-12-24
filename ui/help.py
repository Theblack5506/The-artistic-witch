import pygame as pg
from math import sin, cos, pi
from graphics.colors import BLUE, DARK, DIM, RED, VIOLET
from utils.helpers import text


def draw(s, t):
    s.fill(DARK)
    text(s, "SPELLBOOK", 640, 87, 48)
    text(
        s,
        "Hold the tip still. Trace one large shape, then pause for 0.35 seconds.",
        640,
        163,
        21,
    )
    for j, (name, desc) in enumerate(
        [
            ("Fireball", "25 damage   /   20 MP"),
            ("Shield", "2s defense   /   25 MP"),
            ("Lightning", "18 damage   /   15 MP"),
        ]
    ):
        x = 238 + j * 402
        pts = [
            [(0, -80), (83, 65), (-83, 65), (0, -80)],
            [(75 * cos(i * pi / 24), 75 * sin(i * pi / 24)) for i in range(49)],
            [(-64, -80), (64, -27), (-64, 27), (64, 80)],
        ][j]
        path = [(x + a, 340 + b) for a, b in pts]
        pg.draw.lines(s, (48, 66, 99), False, path, 4)
        q = min(1, (t % 2.5) / 2) * (len(path) - 1)
        k = min(int(q), len(path) - 2)
        pg.draw.lines(
            s,
            [RED, BLUE, VIOLET][j],
            False,
            path[: k + 1] + [pg.Vector2(path[k]).lerp(path[k + 1], q - k)],
            5,
        )
        text(s, name, x, 479, 29)
        text(s, desc, x, 524, 18, DIM)
    text(
        s,
        "P1  RED    Q W E       /       P2  BLUE    I O P       /       F2  switch input",
        640,
        606,
        19,
    )
    text(s, "ESC   Back", 640, 660, 18, DIM)
