import unittest
import numpy as np
from vision.segmentation import segment
from vision.morphology import clean


class Masks(unittest.TestCase):
    def test_reject_orange_purple_and_dark_noise(self):
        frame = np.array([[(10, 130, 240), (235, 20, 175), (0, 0, 33)]], np.uint8)
        for _, _, mask in segment(frame):
            self.assertFalse(mask.any())

    def test_noise(self):
        for v in (0, 128, 255):
            frame = np.full((100, 100, 3), v, np.uint8)
            frame[10, 10] = (0, 0, 255)
            for _, _, mask in segment(frame):
                self.assertFalse(clean(mask).any())
