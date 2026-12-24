from config import cal
from vision.calibration import OPTIONS
from .camera_preview import image
from graphics.colors import BLUE, DARK, DIM
from utils.helpers import text
import pygame as pg


def draw(s, app):
    s.fill(DARK)
    text(s, "WAND CALIBRATION", 640, 55, 32)
    if app.frame is not None:
        image(s, app.frame, pg.Rect(55, 115, 540, 325))
        for i, mask in enumerate(app.masks):
            image(s, mask, pg.Rect(42 + i * 285, 450, 280, 172))
    text(s, app.camera.status, 324, 97, 15, DIM)
    for j, name in enumerate(OPTIONS):
        text(
            s,
            name.upper(),
            742,
            150 + j * 60,
            21,
            BLUE if app.index == j else DIM,
            "midleft",
        )
        text(s, cal[name], 1100, 150 + j * 60, 23)
    text(s, "Keep only each wand tip white in its mask.", 928, 545, 18)
    text(
        s,
        "Up / Down select     Left / Right adjust     Enter saves     Esc cancels",
        640,
        668,
        19,
        DIM,
    )
