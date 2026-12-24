from .main_menu import options
from utils.helpers import text
from graphics.colors import DARK
import pygame as pg


def panel(s):
    overlay = pg.Surface(s.get_size())
    overlay.fill(DARK)
    overlay.set_alpha(196)
    s.blit(overlay, (0, 0))


def draw(s, app):
    panel(s)
    text(s, "PAUSED", 640, 176, 52)
    options(s, app.items, app.index, 280)
