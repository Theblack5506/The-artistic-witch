from config import cal

OPTIONS = {
    "red": (5, 200, 5),
    "blue": (5, 200, 5),
    "area": (5, 2000, 5),
    "smooth": (1, 5, 1),
    "kernel": (1, 9, 2),
    "blur": (1, 11, 2),
}


def adjust(name, direction):
    low, high, step = OPTIONS[name]
    cal[name] = max(low, min(high, cal[name] + direction * step))
