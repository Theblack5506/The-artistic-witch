import numpy as np
import cv2
from config import cal


def clean(mask):
    k = np.ones((cal["kernel"],) * 2, np.uint8)
    opened = cv2.morphologyEx(mask, cv2.MORPH_OPEN, k)
    return cv2.morphologyEx(opened, cv2.MORPH_CLOSE, k)


def fill(stroke):
    # Normalization guarantees that (0,0) is outside the shape.
    exterior = stroke.copy()
    cv2.floodFill(exterior, None, (0, 0), 255)
    holes = cv2.bitwise_not(exterior)
    return stroke | holes, cv2.connectedComponents(holes, connectivity=8)[0] - 1
