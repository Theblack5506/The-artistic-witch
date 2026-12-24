def impact(shot, shielded):
    # The distance is measured from the attacker's edge for either direction.
    progress = shot.x if not shot.owner else 1280 - shot.x
    if shielded and progress >= 812:
        return "block"
    if progress >= 1040:
        return "hit"
