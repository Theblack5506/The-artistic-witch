import cv2
from threading import Thread, Event
from time import monotonic
from collections import deque


class Camera:
    def __init__(self):
        self.frames = deque(maxlen=1)
        self.stop = Event()
        self.worker = None
        self.status = "Starting webcam"
        self.fps = 0

    def start(self):
        if self.worker and self.worker.is_alive():
            return
        self.status = "Starting webcam"
        self.worker = Thread(target=self.capture, daemon=True)
        self.worker.start()

    def capture(self):
        cap = cv2.VideoCapture(0)
        try:
            for prop, value in [
                (cv2.CAP_PROP_FRAME_WIDTH, 640),
                (cv2.CAP_PROP_FRAME_HEIGHT, 480),
                (cv2.CAP_PROP_FPS, 30),
            ]:
                cap.set(prop, value)
            n = 0
            last = monotonic()
            while not self.stop.is_set():
                ok, image = cap.read()
                if not ok:
                    break
                now = monotonic()
                n += 1
                if now > last + 1:
                    self.fps = n / (now - last)
                    last = now
                    n = 0
                h, w = image.shape[:2]
                self.status = f"{w} x {h}"
                self.frames.append((now, cv2.flip(image, 1)))
        finally:
            cap.release()
            self.frames.clear()
            self.status = "Camera offline | F2 keyboard or F4 retry"

    def close(self):
        self.stop.set()
        if self.worker:
            self.worker.join(2)
