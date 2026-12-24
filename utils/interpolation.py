def ease(t):
    t = min(1, max(0, t))
    return t * t * (3 - 2 * t)


def pulse(age, rise, hold, fall):
    return ease(age / rise) * (1 - ease((age - hold) / fall))
