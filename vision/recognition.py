from dataclasses import dataclass, field
import numpy as np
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
    m, images, code, path, peaks = analyze(p, closed)
    m.update(closure=closure, length=np.linalg.norm(np.diff(p, axis=0), axis=1).sum())
    zig = path[[0, *peaks, -1]]
    dx, dy = np.diff(zig, axis=0).T
    if closed:
        if m["holes"] != 1 or m["solidity"] < 0.78:
            reason = "Need one convex loop"
        elif len(peaks) == 3 and 0.35 < m["circularity"] < 0.76:
            reason = "Fireball"
        elif (
            len(peaks) <= 1
            and m["circularity"] >= cfg["circle"]
            and 0.66 < m["aspect"] < 1.52
        ):
            reason = "Shield"
        else:
            reason = "Check corners and roundness"
    elif (
        2 <= len(peaks) <= 4
        and abs(dy.sum()) > 125
        and np.all(abs(dx) > 24)
        and np.all(dx[1:] * dx[:-1] < 0)
        and np.all(dy * np.sign(dy.sum()) > -15)
    ):
        reason = "Lightning"
    else:
        reason = "Close loop or alternate diagonals"
    spell = reason if reason in ("Fireball", "Shield", "Lightning") else ""
    return Result(spell, reason, m, images, code)
