import pygame as pg
import numpy as np
from graphics.colors import DARK, DIM, TEAMS, WHITE
from utils.helpers import text
from .camera_preview import image


def draw(s, app):
    s.fill(DARK)
    text(
        s,
        f"VISION LAB    {app.page + 1}/3     |     TAB next     F3 close     |     Camera {app.camera.fps:.0f}    Render {app.clock.get_fps():.0f} FPS",
        640,
        32,
        19,
    )
    if app.frame is None:
        text(s, app.camera.status, 640, 335)
        return
    for i, tr in enumerate(app.trackers):
        x = 36 + i * 624
        res = tr.result
        if app.page == 0:
            images = [app.frame, app.blur, *app.channels[i][:2]]
            names = ["Mirrored", "Gaussian", "Channel", "Dominance"]
        elif app.page == 1:
            track = np.zeros_like(app.frame)
            for _, (px, py) in tr.trail:
                track[py : py + 8, px : px + 8] = 255
            for px, py in tr.raw:
                track[py : py + 6, px : px + 6] = (0, 170, 255)
            if tr.pos:
                px, py = tr.pos
                track[py : py + 10, px : px + 10] = (0, 255, 0)
            images = [
                app.channels[i][2],
                app.masks[i],
                (tr.labels * 93 % 256).astype("uint8"),
                track,
            ]
            names = ["Threshold", "Morphology", "Labels", "Raw / path / center"]
        else:
            images = res.images if res else []
            names = ["Normalized", "Stroke", "Filled", "Contour / hull"]
        for j, im in enumerate(images):
            rect = pg.Rect(x + j % 2 * 300, 85 + j // 2 * 207, 284, 177)
            text(s, names[j], rect.centerx, rect.top - 14, 14, DIM)
            image(s, im, rect)
        g = tr.gesture
        lines = [
            f"P{i + 1}   {g.state}   {tr.pos}   Area {tr.area}   {tr.speed:.0f} px/s",
            f"{len(g.points)} points    {app.now - g.start if g.points else 0:.2f} s",
        ]
        if res:
            lines.append("Last: " + res.reason)
            metrics = list(res.metrics.items())
            for k in range(0, len(metrics), 4):
                lines.append(
                    "   ".join(
                        f"{key} {value:.2f}" for key, value in metrics[k : k + 4]
                    )
                )
            lines.append("Chain: " + "".join(map(str, res.code[:50])))
        for j, line in enumerate(lines):
            text(s, line, x, 494 + j * 23, 14, TEAMS[i] if j == 0 else WHITE, "midleft")
