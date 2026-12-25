import pygame as pg
from time import monotonic
from config import settings, cal, save
from vision.camera import Camera
from vision.tracking import Tracker
from vision.preprocessing import preprocess
from vision.segmentation import segment
from vision.morphology import clean
from vision.calibration import OPTIONS, adjust
from graphics.renderer import Arena
from ui import (
    hud,
    main_menu,
    calibration_screen,
    debug_screen,
    pause_menu,
    result_screen,
    help,
)
from utils.helpers import text, font
from utils.interpolation import ease
from .round_manager import Match
from .states import Screen as S
from .spells import SPELLS


class App:
    def __init__(self):
        pg.display.init()
        font.cache_clear()
        pg.font.init()
        pg.display.set_caption("The artistic witch")
        self.window = pg.display.set_mode((1280, 720), pg.RESIZABLE)
        self.canvas = pg.Surface((1280, 720))
        self.clock = pg.time.Clock()
        self.full = False
        self.running = True
        self.keys = False
        self.camera = Camera()
        self.frame = None
        self.stamp = 0
        self.hand_offsets = [[0, 0], [0, 0]]
        self.arena = Arena()
        self.match = Match()
        self.now = monotonic()
        self.page = 0
        self.enter(S.MENU)

    def enter(self, state):
        self.stamp = 0
        self.screen = state
        self.index = 0
        self.debug = False
        self.since = self.now
        self.trackers = [Tracker(), Tracker()]
        if state == S.CALIBRATE or (state == S.BATTLE and not self.keys):
            self.camera.start()
        if state == S.MENU:
            self.camera.close()
            self.camera = Camera()
            self.frame = None

    @property
    def items(self):
        if self.screen == S.MENU:
            return [
                "Play",
                "Training",
                "Calibration",
                "How to play",
                "Settings",
                "Exit",
            ]
        if self.screen == S.PAUSE:
            return ["Resume", "Restart round", "Calibration", "Main menu", "Exit"]
        return [
            "Reduced effects: " + str(settings["reduced"]),
            "Infinite training mana: " + str(settings["infinite"]),
            "Back",
        ]

    def auxiliary(self, state):
        self.back = S.PAUSE if self.screen == S.BATTLE else self.screen
        self.original = cal.copy()
        self.enter(state)

    def action(self):
        item = self.items[self.index]
        if item in ("Play", "Training"):
            self.match = Match(item == "Training")
            self.enter(S.BATTLE)
        elif item == "Resume":
            self.enter(S.BATTLE)
        elif item == "Restart round":
            self.match.restart()
            self.enter(S.BATTLE)
        elif item in ("Main menu", "Back"):
            self.enter(S.MENU)
        elif item == "Exit":
            self.running = False
        elif item == "Calibration":
            self.auxiliary(S.CALIBRATE)
        elif item == "How to play":
            self.auxiliary(S.HELP)
        elif item == "Settings":
            self.enter(S.SETTINGS)
        else:
            key = ["reduced", "infinite"][self.index]
            settings[key] = not settings[key]
            save()

    def key(self, k):
        state = self.screen
        if k == pg.K_F11:
            self.full = not self.full
            self.window = pg.display.set_mode(
                (0, 0) if self.full else (1280, 720),
                pg.FULLSCREEN if self.full else pg.RESIZABLE,
            )
        elif k == pg.K_F5:
            settings["reduced"] = not settings["reduced"]
            save()
        elif k == pg.K_F2:
            self.stamp = 0
            self.keys = not self.keys
            self.trackers = [Tracker(), Tracker()]
            if not self.keys and state == S.BATTLE:
                self.camera.start()
        elif k == pg.K_F3 and state == S.BATTLE:
            self.stamp = 0
            self.debug = not self.debug
            if self.debug:
                self.camera.start()
            previous = self.trackers
            self.trackers = [Tracker(), Tracker()]
            for current, old in zip(self.trackers, previous):
                current.result = old.result
        elif self.debug:
            if k == pg.K_TAB:
                self.page = (self.page + 1) % 3
            if k == pg.K_ESCAPE:
                self.debug = False
                self.trackers = [Tracker(), Tracker()]
        elif k in (pg.K_F1, pg.K_F4) and state in (S.MENU, S.BATTLE, S.PAUSE):
            self.auxiliary(S.HELP if k == pg.K_F1 else S.CALIBRATE)
        elif k == pg.K_ESCAPE:
            if state == S.CALIBRATE:
                cal.update(self.original)
            if state == S.MENU:
                self.running = False
            elif state in (S.HELP, S.CALIBRATE):
                self.enter(self.back)
            elif state == S.BATTLE:
                self.enter(S.PAUSE)
            elif state == S.PAUSE:
                self.enter(S.BATTLE)
            else:
                self.enter(S.MENU)
        elif state in (S.MENU, S.PAUSE, S.SETTINGS):
            if k in (pg.K_UP, pg.K_DOWN):
                self.index = (self.index + (1 if k == pg.K_DOWN else -1)) % len(
                    self.items
                )
            if k == pg.K_RETURN:
                self.action()
        elif state == S.CALIBRATE:
            if k in (pg.K_UP, pg.K_DOWN):
                self.index = (self.index + (1 if k == pg.K_DOWN else -1)) % len(OPTIONS)
            if k in (pg.K_LEFT, pg.K_RIGHT):
                adjust(list(OPTIONS)[self.index], 1 if k == pg.K_RIGHT else -1)
            if k == pg.K_RETURN:
                save()
                self.enter(self.back)
        elif state in (S.RESULT, S.ROUND) and k == pg.K_RETURN:
            if state == S.RESULT:
                self.match = Match()
            else:
                self.match.restart()
            self.enter(S.BATTLE)
        elif state == S.BATTLE:
            if k == pg.K_r:
                self.match.restart()
                self.enter(S.BATTLE)
            if self.keys and k in map(ord, "qweiop"):
                n = "qweiop".index(chr(k))
                self.match.round.cast(n // 3, list(SPELLS)[n % 3])

    def vision(self):
        packet = next(iter(self.camera.frames.copy()), None)
        if not packet or self.now - packet[0] > 0.6:
            if self.frame is not None:
                self.trackers = [Tracker(), Tracker()]
            self.frame = None
            return
        if packet[0] == self.stamp:
            return
        self.stamp, self.frame = packet
        self.blur = preprocess(self.frame)
        self.channels = list(segment(self.blur))
        self.masks = [clean(parts[2]) for parts in self.channels]
        for i, tr in enumerate(self.trackers):
            name = tr.update(self.masks[i], self.stamp)
            if name and self.screen == S.BATTLE and not self.keys and not self.debug:
                self.match.round.cast(i, name)
                if name == "Unknown gesture":
                    self.match.round.players[i].message = tr.result.reason

    def render(self, dt):
        s = self.canvas
        b = self.match.round
        if self.screen in (S.BATTLE, S.CALIBRATE):
            self.vision()
        if self.debug:
            return debug_screen.draw(s, self)
        if self.screen == S.CALIBRATE:
            return calibration_screen.draw(s, self)
        if self.screen == S.HELP:
            return help.draw(s, self.now)
        if self.screen == S.MENU:
            return main_menu.draw(s, self)
        if self.screen == S.SETTINGS:
            s.fill((7, 12, 29))
            text(s, "SETTINGS", 640, 180, 42)
            return main_menu.options(s, self.items, self.index, 310)
        if self.screen == S.BATTLE:
            if self.keys or self.frame is not None:
                b.step(dt)
            if b.winner is not None:
                self.enter(S.RESULT if self.match.finish() else S.ROUND)
        aims = []
        for i, tr in enumerate(self.trackers):
            target = (0, 0)
            if not self.keys and tr.gesture.points and self.frame is not None:
                x, y = tr.pos
                w, h = self.frame.shape[1], self.frame.shape[0]
                target = ((x / w - 0.5) * 110, (y / h - 0.5) * 115)
            offset = self.hand_offsets[i]
            for j in range(2):
                offset[j] += (target[j] - offset[j]) * min(1, dt * 16)
            aims.append(
                offset if tr.gesture.points or max(map(abs, offset)) > 0.5 else None
            )
        self.arena.draw(s, b, aims, ease((self.now - self.since) * 2))
        hud.draw(s, self)
        if self.screen == S.PAUSE:
            pause_menu.draw(s, self)
        if self.screen in (S.ROUND, S.RESULT):
            result_screen.draw(s, self)

    def run(self):
        try:
            while self.running:
                dt = min(0.1, self.clock.tick(60) / 1000)
                self.now = monotonic()
                for e in pg.event.get():
                    if e.type == pg.QUIT:
                        self.running = False
                    elif e.type == pg.KEYDOWN:
                        self.key(e.key)
                self.render(dt)
                w, h = self.window.get_size()
                k = min(w / 1280, h / 720)
                view = (
                    self.canvas
                    if k == 1
                    else pg.transform.smoothscale(
                        self.canvas, (int(k * 1280), int(k * 720))
                    )
                )
                if k != 1:
                    self.window.fill("black")
                self.window.blit(view, view.get_rect(center=(w // 2, h // 2)))
                pg.display.flip()
        finally:
            self.camera.close()
            pg.quit()
