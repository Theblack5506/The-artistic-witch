import pygame as pg
from graphics.colors import DARK, DIM, TEAMS
from graphics.trails import draw
from utils.helpers import text


def image(s, frame, rect):
    h, w = frame.shape[:2]
    scale = min(rect.w / w, rect.h / h)
    size = round(w * scale), round(h * scale)
    if frame.ndim == 2:
        frame = frame.repeat(3, axis=1).reshape(h, w, 3)
    surf = pg.image.frombuffer(frame.tobytes(), (w, h), "BGR")
    box = pg.Rect((0, 0), size)
    box.center = rect.center
    s.blit(pg.transform.scale(surf, size), box)
    return box, scale


def preview(s, app):
    rect = pg.Rect(462, 539, 356, 178)
    pg.draw.rect(s, DARK, rect)
    if app.frame is None:
        text(
            s,
            "F2   /   USE CAMERA" if app.keys else app.camera.status,
            640,
            628,
            14,
            DIM,
        )
    else:
        box, scale = image(s, app.frame, rect)
        for tracker, color in zip(app.trackers, TEAMS):
            draw(s, tracker, box, scale, color, app.now)
    pg.draw.rect(s, (82, 109, 148), rect, 2, 10)
