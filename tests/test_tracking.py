import cv2
import numpy as np
import unittest
from vision.segmentation import segment
from vision.preprocessing import preprocess
from vision.tracking import Tracker
from vision.morphology import clean
from tests.test_recognition import SHAPES, resample


def simulate(first, second):
    trackers = [Tracker(), Tracker()]
    events = [[], []]
    paths = [
        np.pad(resample(SHAPES[n], 48), ((6, 24), (0, 0)), mode="edge")
        for n in (first, second)
    ]
    for j, (a, b) in enumerate(zip(*paths)):
        frame = np.full((300, 540, 3), 74, np.uint8)
        cv2.circle(frame, tuple(np.int32(a + [48, 62])), 10, (10, 10, 224), -1)
        cv2.circle(frame, tuple(np.int32(b + [308, 62])), 10, (240, 22, 9), -1)
        for i, (_, _, mask) in enumerate(segment(preprocess(frame))):
            event = trackers[i].update(clean(mask), j / 30)
            if event:
                events[i].append(event)
    return events


class Tracking(unittest.TestCase):
    def test_both(self):
        for a, b in [
            ("Fireball", "Shield"),
            ("Lightning", "Fireball"),
            ("Shield", "Lightning"),
        ]:
            self.assertEqual(simulate(a, b), [[a], [b]])

    def test_loss(self):
        tr = Tracker()
        mask = np.zeros((80, 120), np.uint8)
        mask[30:42, 30:45] = 255
        tr.update(mask, 0)
        tr.update(mask * 0, 0.05)
        self.assertIsNotNone(tr.pos)
        tr.update(mask * 0, 0.4)
        self.assertIsNone(tr.pos)
        self.assertFalse(tr.trail)
