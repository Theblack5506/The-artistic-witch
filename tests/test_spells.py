import unittest
from game.combat import Combat


class Spells(unittest.TestCase):
    def test_cooldown(self):
        c = Combat()
        c.cast(0, "Fireball")
        c.cast(0, "Fireball")
        self.assertEqual(c.players[0].mana, 80)
        c.step(2)
        self.assertEqual(c.players[0].mana, 96)
        c.players[0].mana = 0
        c.cast(0, "Lightning")
        self.assertEqual(c.players[0].casts, 1)
