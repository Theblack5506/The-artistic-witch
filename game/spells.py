from typing import NamedTuple


class Spell(NamedTuple):
    damage: int
    cost: int
    cooldown: float
    speed: int


SPELLS = {
    "Fireball": Spell(25, 20, 1.5, 610),
    "Shield": Spell(0, 25, 4, 0),
    "Lightning": Spell(18, 15, 2, 1600),
}
