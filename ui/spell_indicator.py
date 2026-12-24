import pygame as pg
from game.spells import SPELLS
from utils.helpers import text
from graphics.colors import DIM, TEAMS


def row(s, p, i, t):
    x = 233 + i * 814
    for j, (name, spec) in enumerate(SPELLS.items()):
        cx = x + (j - 1) * 133
        left = max(0, p.ready.get(name, 0) - t)
        col = DIM if left else TEAMS[i]
        if j == 0:
            pg.draw.polygon(s, col, [(cx, 600), (cx - 9, 617), (cx + 9, 617)], 2)
        if j == 1:
            pg.draw.circle(s, col, (cx, 609), 9, 2)
        if j == 2:
            pg.draw.lines(
                s,
                col,
                False,
                [(cx + 5, 599), (cx - 6, 610), (cx + 5, 608), (cx - 5, 618)],
                2,
            )
        pg.draw.line(s, (45, 58, 82), (cx - 43, 682), (cx + 43, 682), 2)
        pg.draw.line(
            s, col, (cx - 43, 682), (cx + 43 - 86 * left / spec.cooldown, 682), 2
        )
        text(s, name.upper(), cx, 635, 17, DIM if left else TEAMS[i])
        text(
            s,
            f"{left:.1f}s" if left else f"{'QWEIOP'[3 * i + j]}   /   {spec.cost} MP",
            cx,
            664,
            14,
            DIM,
        )
