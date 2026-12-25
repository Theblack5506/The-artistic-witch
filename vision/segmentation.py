import cv2
from config import cal


def segment(frame):
    b, g, r = cv2.split(frame)
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    hues = {
        "red": cv2.inRange(hsv, (0, 65, 35), (9, 255, 255))
        | cv2.inRange(hsv, (169, 65, 35), (179, 255, 255)),
        "blue": cv2.inRange(hsv, (96, 65, 35), (133, 255, 255)),
    }
    for name, primary, other in [("red", r, b), ("blue", b, r)]:
        dominance = cv2.subtract(primary, cv2.max(g, other))
        # Relative contrast tolerates shadows. Limit gain in near-black pixels.
        contrast = cv2.divide(dominance, cv2.max(primary, 110), scale=255)
        yield (
            primary,
            dominance,
            hues[name] & cv2.compare(contrast, cal[name], cv2.CMP_GT),
        )
