import numpy as np


def resample(points, n=64):
    # Equal distances make direction measurements independent of drawing speed.
    distance = np.r_[0, np.cumsum(np.linalg.norm(np.diff(points, axis=0), axis=1))]
    samples = np.linspace(0, distance[-1], n)
    return np.column_stack([np.interp(samples, distance, v) for v in points.T])
