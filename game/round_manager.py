from .combat import Combat


class Match:
    def __init__(self, training=False):
        self.score = [0, 0]
        self.round = Combat(training)

    def finish(self):
        if self.round.winner != 2:
            self.score[self.round.winner] += 1
        return max(self.score) == 2

    def restart(self):
        self.round = Combat(self.round.training)
