import numpy as np
import cv2
from config import cal
from math import dist


def select(mask, previous, expected_area=0, max_distance=None):
    _, labels, stats, centers = cv2.connectedComponentsWithStats(mask, connectivity=8)
    areas = stats[:, cv2.CC_STAT_AREA]
    best = 0
    point = None
    area = 0
    for i in np.flatnonzero((areas >= cal["area"]) & (areas < mask.size * 0.12)):
        if not i:
            continue
        center = tuple(map(int, centers[i]))
        distance = dist(center, previous) if previous else 0
        if max_distance is not None and distance > max_distance:
            continue
        size = int(areas[i])
        if expected_area:
            size = min(size, expected_area) / max(size, expected_area)
        score = size / (1 + (distance / 55) ** 2)
        if score > best:
            best = score
            point = center
            area = int(areas[i])
    return point, area, labels
