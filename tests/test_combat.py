import unittest
from game.combat import Combat
from game.round_manager import Match


class Battle(unittest.TestCase):
    def test_block(self):
        c = Combat()
        c.cast(0, "Fireball")
        c.cast(1, "Shield")
        for _ in range(120):
            c.step(1 / 60)
        self.assertEqual(c.players[1].blocks, 1)
        self.assertEqual(c.players[1].hp, 100)

    def test_draw(self):
        c = Combat()
        for i in range(2):
            c.players[i].hp = 10
            c.cast(i, "Lightning")
        c.step(0.5)
        self.assertEqual(c.winner, 2)

    def test_match(self):
        m = Match()
        for j in range(2):
            m.round.cast(0, "Fireball")
            m.round.step(1.2)
            m.round.step(59)
            self.assertEqual(m.round.players[1].hp, 75)
            self.assertEqual(m.finish(), bool(j))
            m.restart()

    def test_training(self):
        c = Combat(True)
        c.cast(0, "Lightning")
        c.step(61)
        self.assertIsNone(c.winner)
        self.assertEqual(c.players[1].hp, 100)
