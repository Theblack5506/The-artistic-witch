from dataclasses import dataclass
from .spells import SPELLS


@dataclass
class Projectile:
    owner: int
    name: str
    x: float
    age: float = 0

    def move(self, dt):
        self.age += dt
        self.x += dt * SPELLS[self.name].speed * (1 - 2 * self.owner)
