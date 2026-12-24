from dataclasses import dataclass, field


@dataclass
class Player:
    hp: int = 100
    mana: float = 100
    ready: dict = field(default_factory=dict)
    shield: float = 0
    cast: float = -10
    hit: float = -10
    spell: str = ""
    message: str = ""
    message_end: float = 0
    casts: int = 0
    blocks: int = 0
