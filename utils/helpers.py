from functools import lru_cache
import pygame as pg


@lru_cache(None)
def font(size):
    return pg.font.SysFont("segoeui", size, bold=True)


def text(screen, value, x, y, size=18, color=(235, 246, 255), align="center"):
    image = font(size).render(str(value), True, color)
    rect = image.get_rect()
    setattr(rect, align, (round(x), round(y)))
    screen.blit(image, rect)
