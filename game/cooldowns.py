from .spells import SPELLS


def check(p, name, t):
    if p.ready.get(name, 0) > t:
        return "Cooling down"
    if p.mana < SPELLS[name].cost:
        return "Need mana"
    return ""
