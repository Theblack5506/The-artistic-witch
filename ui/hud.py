import pygame as pg
from math import ceil
from graphics.colors import TEAMS, WHITE, GOLD
from utils.helpers import text
from .camera_preview import preview
from .spell_indicator import row


def draw(s, app):
    b = app.match.round
    text(s, "W I Z A R D    D U E L", 640, 30, 19)
    text(
        s,
        "TRAINING" if b.training else f"{max(0, ceil(60 - b.t)):02}",
        640,
        78,
        24 if b.training else 42,
    )
    for i, p in enumerate(b.players):
        x = 52 + 740 * i
        c = TEAMS[i]
        text(s, ["P1   /   EMBER", "P2   /   TIDE"][i], x, 30, 19, c, "midleft")
        text(s, f"{p.hp} HP     {int(p.mana)} MP", x + 435, 30, 16, WHITE, "midright")
        for y, h, value, col in [(52, 14, p.hp, c), (74, 7, p.mana, (93, 153, 255))]:
            pg.draw.rect(s, (38, 48, 74), (x, y, 435, h), border_radius=6)
            w = round(value * 4.35)
            pg.draw.rect(s, col, (x + (435 - w) * i, y, w, h), border_radius=6)
        for j in range(2):
            pg.draw.circle(
                s,
                c if app.match.score[i] > j else (50, 62, 86),
                (x + 12 + j * 22, 102),
                6,
            )
        tracker = app.trackers[i]
        cx = 233 + 814 * i
        msg = (
            p.message
            if p.message_end > b.t
            else "KEYBOARD"
            if app.keys
            else tracker.gesture.state.replace("_", " ")
        )
        text(s, msg, cx, 583, 23, c)
        row(s, p, i, b.t)
        if b.training and tracker.result:
            m = tracker.result.metrics
            text(
                s,
                f"{tracker.result.reason}   C {m.get('circularity', 0):.2f}   turns {m.get('corners', 0)}",
                cx,
                697,
                14,
            )
    preview(s, app)
    if app.keys and app.frame is not None:
        text(s, "KEYBOARD", 640, 517, 14, GOLD)
