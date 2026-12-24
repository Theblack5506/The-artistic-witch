from utils.interpolation import pulse


def pose(player, t):
    cast = pulse(t - player.cast, 0.12, 0.27, 0.3)
    shield = pulse(t - player.shield + 2, 0.15, 1.78, 0.22) if player.shield else 0
    hit = pulse(t - player.hit, 0.09, 0.13, 0.25)
    return max(cast, shield), hit, shield
