import numpy as np
from math import sqrt

DIRECTIONS = [(1, 0), (1, -1), (0, -1), (-1, -1), (-1, 0), (-1, 1), (0, 1), (1, 1)]


def boundary(contour):
    points = contour.reshape(-1, 2)
    return [
        DIRECTIONS.index(tuple(d))
        for d in np.roll(points, -1, axis=0) - points
        if d.any()
    ]


def perimeter(code):
    return sum(sqrt(2) if d % 2 else 1 for d in code)


def directions(points):
    dx, dy = np.diff(points, axis=0).T
    return np.rint(np.arctan2(-dy, dx) * 4 / np.pi).astype(int) % 8
