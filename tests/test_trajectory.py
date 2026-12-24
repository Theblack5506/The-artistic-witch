import unittest
from vision.trajectory import Gesture


class Recording(unittest.TestCase):
    def test_no_repeat(self):
        g = Gesture()
        results = []
        for j in range(120):
            path = g.update((min(100, j * 5), 15), j / 30)
            if path:
                results.append(path)
        self.assertEqual(len(results), 1)
