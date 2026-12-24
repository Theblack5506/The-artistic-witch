import unittest
import numpy as np
from vision.components import select


class Components(unittest.TestCase):
    def test_center(self):
        m = np.zeros((200, 300), np.uint8)
        self.assertIsNone(select(m, None)[0])
        m[25:36, 30:41] = 255
        m[100:121, 200:221] = 255
        self.assertEqual(select(m, None)[:2], ((210, 110), 441))
        self.assertEqual(select(m, (35, 30))[0], (35, 30))
