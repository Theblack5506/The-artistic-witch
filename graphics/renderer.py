import pygame as pg
from . import stickman, background, effects
from config import settings


class Arena:
    def __init__(self):
        self.layer = pg.Surface((1280, 540))
        self.small = pg.Surface((160, 68))
        self.half = pg.Surface((640, 270))
        self.bloom = pg.Surface((1280, 540))

    def draw(self, s, battle, aims, ending=0):
        t = battle.t
        background.draw(s, t)
        self.layer.fill("black")
        for i, p in enumerate(battle.players):
            pose = (
                0
                if battle.winner in (None, 2)
                else ending * (1 if battle.winner == i else -1)
            )
            stickman.draw(self.layer, i, p, t, aims[i], pose)
        effects.draw(self.layer, battle)
        if not settings["reduced"]:
            # Work at half resolution for the soft light pass only.
            pg.transform.scale(self.layer, (640, 270), self.half)
            pg.transform.smoothscale(self.half, (160, 68), self.small)
            pg.transform.smoothscale(self.small, (640, 270), self.half)
            bloom = pg.transform.scale(self.half, (1280, 540), self.bloom)
            s.blit(bloom, (0, 0), special_flags=pg.BLEND_ADD)
            reflection = pg.transform.flip(
                pg.transform.scale(
                    self.layer.subsurface((0, 391, 1280, 140)), (1280, 70)
                ),
                False,
                True,
            )
            reflection.set_alpha(42)
            s.blit(reflection, (0, 531))
        s.blit(self.layer, (0, 0), special_flags=pg.BLEND_ADD)
