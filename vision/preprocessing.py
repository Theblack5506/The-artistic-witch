import cv2
from config import cal


def preprocess(frame):
    k = cal["blur"]
    return cv2.GaussianBlur(frame, (k, k), 0)
