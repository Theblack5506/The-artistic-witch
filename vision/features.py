import cv2 as cv
import numpy as np
from .chain_code import boundary, perimeter, directions
from .morphology import fill
from utils.geometry import resample
from itertools import groupby


def analyze(p, closed):
    span = np.ptp(p, axis=0)
    q = (p - p.min(axis=0) - span / 2) * 220 / max(span) + 128
    raw = np.zeros((256, 256), np.uint8)
    cv.polylines(raw, [np.int32(q)], False, 255, 3)
    stroke = raw.copy()
    if closed:
        cv.line(stroke, tuple(np.int32(q[0])), tuple(np.int32(q[-1])), 255, 3)
        stroke = cv.morphologyEx(stroke, cv.MORPH_CLOSE, np.ones((3, 3), np.uint8))
    filled, holes = fill(stroke) if closed else (stroke, 0)
    contour = max(
        cv.findContours(filled, cv.RETR_EXTERNAL, cv.CHAIN_APPROX_NONE)[0],
        key=cv.contourArea,
    )
    hull = cv.convexHull(contour)
    code = boundary(contour)
    area = cv.contourArea(contour)
    length = perimeter(code)
    view = cv.cvtColor(filled, cv.COLOR_GRAY2BGR)
    cv.drawContours(view, [hull], -1, (255, 120, 0), 2)
    cv.drawContours(view, [contour], -1, (0, 255, 70), 1)
    # Compare directions on either side of each sample. Merge adjacent peaks.
    path = resample(np.vstack([q, q[0]]) if closed else q, 65)
    if closed:
        path = path[:-1]
    left = path - np.roll(path, 4, axis=0)
    right = np.roll(path, -4, axis=0) - path
    turn = np.abs(
        np.arctan2(
            left[:, 0] * right[:, 1] - left[:, 1] * right[:, 0],
            (left * right).sum(axis=1),
        )
    )
    if not closed:
        turn[:4] = 0
        turn[-4:] = 0
    peaks = []
    for i in np.argsort(-turn):
        if turn[i] < 1.05:
            break
        if all(
            (min(abs(i - j), 64 - abs(i - j)) if closed else abs(i - j)) > 7
            for j in peaks
        ):
            peaks.append(int(i))
    runs = [(int(k), len(list(group))) for k, group in groupby(directions(path))]
    runs = [(k, n) for k, n in runs if n >= 3]
    freq = np.bincount(code, minlength=8)
    winding = np.sum(
        path[:, 0] * np.roll(path[:, 1], -1) - path[:, 1] * np.roll(path[:, 0], -1)
    )
    y, x = np.where(filled > 0)
    metrics = dict(
        cx=float(x.mean()),
        cy=float(y.mean()),
        dominant=int(freq.argmax()),
        CW=int(winding > 0),
        corners=len(peaks),
        holes=holes,
        aspect=span[0] / max(1, span[1]),
        circularity=4 * np.pi * area / max(1, length**2),
        solidity=area / max(1, cv.contourArea(hull)),
        extent=area / max(1, np.prod(span * 220 / max(span) + 4)),
        pixels=np.count_nonzero(filled),
        perimeter=length,
        sections=len(runs),
        turns=max(0, len(runs) - 1),
    )
    return metrics, [raw, stroke, filled, view], code, path, sorted(peaks)
