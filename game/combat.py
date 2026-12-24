from .spells import SPELLS
from .player import Player
from .cooldowns import check
from .collision import impact
from .projectile import Projectile
from config import settings


class Combat:
    def __init__(self, training=False):
        self.players = [Player(), Player()]
        self.t = 0
        self.training = training
        self.shots = []
        self.effects = []
        self.winner = None

    def cast(self, i, name):
        if self.winner is not None:
            return
        p = self.players[i]
        error = check(p, name, self.t) if name in SPELLS else "Unknown gesture"
        p.message = error or name
        p.message_end = self.t + 1
        if error:
            return
        spell = SPELLS[name]
        p.casts += 1
        p.cast = self.t
        p.spell = name
        p.ready[name] = self.t + spell.cooldown
        if not (self.training and settings["infinite"]):
            p.mana -= spell.cost
        if name == "Shield":
            p.shield = self.t + 2
        else:
            self.shots.append(Projectile(i, name, 362 if not i else 918))

    def step(self, dt):
        if self.winner is not None:
            return
        self.t += dt
        for p in self.players:
            p.mana = min(100, p.mana + dt * 8)
        self.effects = [e for e in self.effects if self.t - e[0] < 0.85]
        for shot in self.shots[:]:
            shot.move(dt)
            p = self.players[1 - shot.owner]
            event = impact(shot, p.shield > self.t)
            if not event:
                continue
            self.shots.remove(shot)
            if event == "block":
                p.blocks += 1
                msg = "PERFECT BLOCK" if p.shield - self.t > 1.7 else "BLOCKED"
            else:
                damage = SPELLS[shot.name].damage
                if not self.training:
                    p.hp = max(0, p.hp - damage)
                p.hit = self.t
                msg = f"-{damage}"
            self.effects.append((self.t, shot.x, msg, shot.name))
        # Resolve both players' hits before deciding the outcome.
        a, b = self.players
        if not self.training and (self.t >= 60 or min(a.hp, b.hp) == 0):
            self.winner = 2 if a.hp == b.hp else int(a.hp < b.hp)
