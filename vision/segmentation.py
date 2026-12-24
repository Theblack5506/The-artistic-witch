import cv2
from config import cal


def segment(frame):
    b, g, r = cv2.split(frame)
    for name, primary, other in [("red", r, b), ("blue", b, r)]:
        dominance = cv2.subtract(primary, cv2.max(g, other))
        yield (
            primary,
            dominance,
            cv2.threshold(dominance, cal[name], 255, cv2.THRESH_BINARY)[1],
        )
