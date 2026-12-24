from math import sin


def joints(x, d, t, cast, hit, aim, ending):
    # A fixed base means only the torso and arm targets shift.
    bob = 4 * sin(t * 3 + d)
    neck = (
        x + d * (7 + 25 * cast - 38 * hit),
        343 + bob + hit * 14 + max(0, -ending) * 112,
    )
    tip = (
        neck[0] + d * (125 + 19 * cast) + aim[0],
        neck[1] - 30 + 27 * cast + aim[1] - 99 * max(0, ending),
    )
    hand = (tip[0] - d * 44, tip[1] + 18 - 15 * cast)
    elbow = ((neck[0] + hand[0]) / 2, (neck[1] + hand[1]) / 2 + 25 - 21 * cast)
    return neck, tip, hand, elbow
