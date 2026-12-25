import unittest
from vision.trajectory import Gesture


class Recording(unittest.TestCase):
    def test_slow_start(self):
        g = Gesture()
        for i in range(20):
            g.update((i, 20), i / 30)
        self.assertEqual(g.state, "DRAWING")
        self.assertEqual(g.points[0], (0, 20))

    def test_pause_then_shaky_finish(self):
        g = Gesture()
        for j in range(10):
            g.update((j * 10, 0), j / 30)
        self.assertIsNone(g.update((90, 0), 0.72))
        g.update((100, 20), 0.75)
        results = [g.update((100 + (-1) ** j * 3, 20), 0.75 + j / 30)
                   for j in range(1, 22)]
        self.assertEqual(sum(r is not None for r in results), 1)

    def test_no_repeat(self):
        g = Gesture()
        results = []
        for j in range(120):
            path = g.update((min(100, j * 5), 15), j / 30)
            if path:
                results.append(path)
        self.assertEqual(len(results), 1)
