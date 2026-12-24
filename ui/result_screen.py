from utils.helpers import text
from graphics.colors import DARK, DIM, GOLD, TEAMS
from game.states import Screen
import pygame as pg


def draw(s, app):
    m = app.match
    b = m.round
    final = app.screen == Screen.RESULT
    pg.draw.rect(s, DARK, (406, 158, 468, 330), border_radius=18)
    text(s, "MATCH COMPLETE" if final else "ROUND COMPLETE", 640, 197, 17, DIM)
    text(s, "DRAW" if b.winner == 2 else f"P{b.winner + 1} WINS", 640, 254, 46, GOLD)
    text(s, f"{m.score[0]}    /    {m.score[1]}", 640, 314, 27)
    for i, p in enumerate(b.players):
        text(
            s,
            f"P{i + 1}     {p.hp} HP     {p.casts} casts     {p.blocks} blocks",
            640,
            362 + i * 28,
            16,
            TEAMS[i],
        )
    text(
        s,
        "ENTER   " + ("Replay match" if final else "Next round") + "     ESC   Menu",
        640,
        450,
        16,
    )
