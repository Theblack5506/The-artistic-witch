import unittest
import numpy as np
from vision.segmentation import segment
from vision.morphology import clean


class Masks(unittest.TestCase):
    def test_noise(self):
        for v in (0, 128, 255):
            frame = np.full((100, 100, 3), v, np.uint8)
            frame[10, 10] = (0, 0, 255)
            for _, _, mask in segment(frame):
                self.assertFalse(clean(mask).any())
