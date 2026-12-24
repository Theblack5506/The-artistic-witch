import os

os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
import unittest
from unittest.mock import patch
import numpy as np
import cv2
import pygame as pg
from game.engine import App, S
from vision.camera import Camera
from tests.test_recognition import SHAPES, resample


class UI(unittest.TestCase):
    def setUp(self):
        self.app = App()
        self.addCleanup(pg.quit)
        self.addCleanup(self.app.camera.close)

    def test_navigation(self):
        a = self.app
        for key in [
            pg.K_F1,
            pg.K_ESCAPE,
            pg.K_F2,
            pg.K_RETURN,
            pg.K_q,
            pg.K_o,
            pg.K_ESCAPE,
            pg.K_ESCAPE,
        ]:
            a.key(key)
            a.render(0.01)
        self.assertEqual(a.screen, S.BATTLE)
        for expected in (S.ROUND, S.RESULT):
            a.match.round.players[1].hp = 0
            a.render(0.02)
            a.render(0.02)
            self.assertEqual(a.screen, expected)
            a.key(pg.K_RETURN)
        self.assertEqual(a.match.score, [0, 0])

    @patch.object(Camera, "start")
    def test_camera_to_combat(self, start):
        a = self.app
        a.key(pg.K_RETURN)
        paths = [
            np.pad(resample(SHAPES[n], 48), ((6, 22), (0, 0)), mode="edge")
            for n in ("Fireball", "Shield")
        ]
        for j, (p, q) in enumerate(zip(*paths)):
            frame = np.zeros((300, 540, 3), np.uint8)
            cv2.circle(frame, tuple(np.int32(p + [48, 62])), 10, (0, 0, 230), -1)
            cv2.circle(frame, tuple(np.int32(q + [308, 62])), 10, (230, 0, 0), -1)
            a.now = 1 + j / 30
            a.camera.frames.append((a.now, frame))
            a.vision()
            a.vision()
            a.match.round.step(1 / 30)
        a.match.round.step(0.6)
        self.assertEqual(a.match.round.players[1].blocks, 1)
        self.assertEqual([p.casts for p in a.match.round.players], [1, 1])
        a.key(pg.K_F3)
        for _ in range(3):
            a.render(0.01)
            a.key(pg.K_TAB)
        a.key(pg.K_F3)
        a.key(pg.K_F4)
        a.render(0.01)
        self.assertEqual(a.screen, S.CALIBRATE)
        a.key(pg.K_ESCAPE)
        self.assertEqual(a.screen, S.PAUSE)
