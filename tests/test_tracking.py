import cv2
import numpy as np
import unittest
from vision.segmentation import segment
from vision.preprocessing import preprocess
from vision.tracking import Tracker
from vision.morphology import clean
from tests.test_recognition import SHAPES, resample


def simulate(first, second, samples=48, colors=((10, 10, 224), (240, 22, 9)), shaky=False):
    trackers = [Tracker(), Tracker()]
    events = [[], []]
    paths = [
        np.pad(resample(SHAPES[n], samples), ((6, 24), (0, 0)), mode="edge")
        for n in (first, second)
    ]
    if shaky:
        rng = np.random.default_rng(84)
        for path in paths:
            path[:] = path * 0.7 + rng.normal(0, 2, path.shape)
            path[-26:] = path[-27] + rng.integers(-3, 4, (26, 2))
    for j, (a, b) in enumerate(zip(*paths)):
        frame = np.full((300, 540, 3), 74, np.uint8)
        cv2.circle(frame, tuple(np.int32(a + [48, 62])), 10, colors[0], -1)
        cv2.circle(frame, tuple(np.int32(b + [308, 62])), 10, colors[1], -1)
        for i, (_, _, mask) in enumerate(segment(preprocess(frame))):
            event = trackers[i].update(clean(mask), j / 30)
            if event:
                events[i].append(event)
    return events


class Tracking(unittest.TestCase):
    def test_approach_then_remove_marker(self):
        for name in ("Fireball", "Shield", "Lightning"):
            tr = Tracker()
            path = resample(SHAPES[name], 48) + [160, 90]
            approach = np.linspace(path[0] - [130, 65], path[0], 14)
            events = []
            for j, point in enumerate([*approach, *path, *([None] * 24)]):
                mask = np.zeros((300, 400), np.uint8)
                if point is not None:
                    cv2.circle(mask, tuple(np.int32(point)), 9, 255, -1)
                event = tr.update(mask, j / 30)
                if event:
                    events.append(event)
            self.assertEqual(events, [name])

    def test_shaky_camera_strokes(self):
        for a, b in [("Shield", "Lightning"), ("Fireball", "Shield")]:
            self.assertEqual(simulate(a, b, 32, shaky=True), [[a], [b]])

    def test_fast_dim_markers(self):
        events = simulate("Fireball", "Shield", 24, ((21, 26, 65), (72, 34, 20)))
        self.assertEqual(events, [["Fireball"], ["Shield"]])

    def test_distractor_after_missing_frame(self):
        tr = Tracker()
        for i, x in enumerate([30, 60, None, 120]):
            mask = np.zeros((200, 300), np.uint8)
            if x:
                cv2.circle(mask, (x, 100), 8, 255, -1)
            if i == 3:
                cv2.circle(mask, (58, 100), 22, 255, -1)
            tr.update(mask, i / 30)
        self.assertEqual(tr.pos, (120, 100))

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
