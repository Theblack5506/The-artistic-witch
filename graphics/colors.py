RED = (255, 63, 90)
BLUE = (41, 220, 255)
TEAMS = (RED, BLUE)
GOLD = (255, 171, 55)
VIOLET = (158, 122, 255)
WHITE = (235, 246, 255)
DIM = (145, 169, 205)
DARK = (7, 12, 29)


def tint(color, k):
    return tuple(int(v * max(0, min(k, 1))) for v in color)
