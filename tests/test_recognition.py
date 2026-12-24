import unittest
import numpy as np
from utils.geometry import resample
from vision.recognition import recognize

angles = np.linspace(0, 2 * np.pi, 65)
SHAPES = {
    "Shield": np.column_stack([np.cos(angles), np.sin(angles)]) * 80 + 80,
    "Fireball": np.array([[80, 0], [160, 160], [0, 160], [80, 0]]),
    "Lightning": np.array([[0, 0], [105, 55], [0, 107], [105, 160]]),
}


class Recognition(unittest.TestCase):
    def test_shapes(self):
        rng = np.random.default_rng(55)
        for name, p in SHAPES.items():
            for scale in [0.55, 1, 1.4]:
                for noise in [0, 0.65]:
                    q = (
                        resample(p, 60) * scale
                        + [40, 18]
                        + rng.normal(0, noise, (60, 2))
                    )
                    with self.subTest(name=name, scale=scale, noise=noise):
                        self.assertEqual(recognize(q).spell, name)

    def test_reject(self):
        for q in [
            [],
            [(1, 2)] * 16,
            resample(np.array([[0, 0], [50, 50]])),
            resample(np.array([[0, 0], [120, 0], [120, 120], [0, 120], [0, 0]])),
        ]:
            self.assertFalse(recognize(q).spell)
