from dataclasses import dataclass, field
import numpy as np
import cv2
from config import settings as cfg
from .features import analyze


@dataclass
class Result:
    spell: str = ""
    reason: str = ""
    metrics: dict = field(default_factory=dict)
    images: list = field(default_factory=list)
    code: list = field(default_factory=list)


def recognize(points):
    result = classify(points)
    if result.spell or len(points) < cfg["minimum"] + 2:
        return result
    # A player may move to the starting corner and draw without pausing.
    # Retry only a near-closed loop that occupies most of the stroke.
    p = np.asarray(points, float)
    travel = np.r_[0, np.cumsum(np.linalg.norm(np.diff(p, axis=0), axis=1))]
    early = np.flatnonzero(travel <= 0.42 * travel[-1])
    start = int(np.argmin(np.linalg.norm(p[early] - p[-1], axis=1)))
    if start and travel[start] >= cfg["start"]:
        loop = p[start:]
        if np.linalg.norm(loop[0] - loop[-1]) <= 0.19 * np.linalg.norm(np.ptp(loop, axis=0)):
            retry = classify(loop)
            if retry.spell in ("Fireball", "Shield"):
                return retry
    return result


def classify(points):
    p = np.asarray(points, float)
    if len(p) < cfg["minimum"]:
        return Result(reason="Too few points")
    p = p[np.r_[True, np.any(np.diff(p, axis=0) != 0, axis=1)]]
    if len(p) < cfg["minimum"]:
        return Result(reason="Too few distinct samples")
    span = np.ptp(p, axis=0)
    if max(span) < cfg["size"] or min(span) < 12:
        return Result(reason="Too small or narrow")
    closure = np.linalg.norm(p[-1] - p[0]) / np.linalg.norm(span)
    closed = closure <= cfg["closure"]
    # Simplify relative to the drawing size so camera jitter doesn't create corners.
    scale = max(span)
    contour = p.astype(np.float32)
    if len(p) >= 14:
        contour[1:-1] = (p[:-2] + 2 * p[1:-1] + p[2:]) / 4
    smooth = cv2.approxPolyDP(contour, 0.035 * scale, closed).reshape(-1, 2)
    if len(smooth) < 3:
        return Result(reason="Draw a wider shape")
    m, images, code, _, _ = analyze(smooth, closed)
    m.update(closure=closure, length=np.linalg.norm(np.diff(p, axis=0), axis=1).sum())
    zig = cv2.approxPolyDP(contour, 0.12 * scale, False).reshape(-1, 2)
    dx, dy = np.diff(zig, axis=0).T
    if closed:
        hull = cv2.convexHull(contour)
        triangle_area, _ = cv2.minEnclosingTriangle(hull)
        triangle_fit = cv2.contourArea(hull) / max(1, triangle_area)
        if m["holes"] != 1 or m["solidity"] < 0.76:
            reason = "Need one convex loop"
        elif triangle_fit > 0.79 and m["circularity"] > 0.30:
            reason = "Fireball"
        elif (
            len(cv2.approxPolyDP(hull, 0.055 * scale, True)) >= 5
            and m["circularity"] >= cfg["circle"]
            and 0.52 < m["aspect"] < 1.92
        ):
            reason = "Shield"
        else:
            reason = "Check corners and roundness"
    elif (
        4 <= len(zig) <= 6
        and abs(dy.sum()) > 0.40 * scale
        and np.all(abs(dx) > 0.13 * scale)
        and np.all(dx[1:] * dx[:-1] < 0)
        and np.all(dy * np.sign(dy.sum()) > -0.16 * scale)
    ):
        reason = "Lightning"
    else:
        reason = "Close loop or alternate diagonals"
    spell = reason if reason in ("Fireball", "Shield", "Lightning") else ""
    return Result(spell, reason, m, images, code)
