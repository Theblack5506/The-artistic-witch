import numpy as np
import cv2
from config import cal
from math import dist


def select(mask, previous):
    count, labels = cv2.connectedComponents(mask, connectivity=8)
    areas = np.bincount(labels.ravel(), minlength=count)
    best = 0
    point = None
    area = 0
    for i in np.flatnonzero((areas >= cal["area"]) & (areas < mask.size * 0.12)):
        if not i:
            continue
        y, x = np.where(labels == i)
        center = int(x.mean()), int(y.mean())
        score = (
            areas[i] / (1 + (dist(center, previous) / 55) ** 2)
            if previous
            else areas[i]
        )
        if score > best:
            best = score
            point = center
            area = int(areas[i])
    return point, area, labels
