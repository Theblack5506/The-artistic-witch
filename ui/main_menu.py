import pygame as pg
from utils.helpers import text
from graphics.colors import BLUE, DIM, GOLD, WHITE
from graphics import background, stickman
from game.player import Player


def options(s, items, index, y):
    for j, name in enumerate(items):
        cy = y + j * 51
        active = j == index
        pg.draw.rect(
            s,
            (25, 58, 86) if active else (15, 25, 49),
            (465, cy - 21, 350, 43),
            border_radius=10,
        )
        if active:
            pg.draw.rect(s, BLUE, (465, cy - 21, 350, 43), 2, 10)
        text(s, name, 640, cy, 19, WHITE if active else DIM)


def draw(s, app):
    background.draw(s, app.now)
    for i in range(2):
        stickman.draw(s, i, Player(), app.now)
    text(s, "W A N D    A R E N A", 640, 65, 17, BLUE)
    text(s, "The artistic witch", 640, 141, 77)
    options(s, app.items, app.index, 240)
    text(
        s,
        "ARROWS   /   SELECT       ENTER   /   CONFIRM       F2   /   INPUT",
        640,
        606,
        17,
        DIM,
    )
    text(s, "KEYBOARD MODE" if app.keys else "WEBCAM MODE", 640, 655, 16, GOLD)
