import unittest
import numpy as np
from vision.chain_code import boundary, perimeter, directions


class Chain(unittest.TestCase):
    def test_square(self):
        code = boundary(np.array([[0, 0], [1, 0], [1, 1], [0, 1]]))
        self.assertEqual(code, [0, 6, 4, 2])
        self.assertEqual(perimeter(code), 4)
        self.assertEqual(
            directions(np.array([[0, 0], [8, -8], [15, -8]])).tolist(), [1, 0]
        )
