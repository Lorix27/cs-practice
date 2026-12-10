import numpy as np


def make_hours():
    return np.arange(0, 22, 3).tolist()


def vector_report(values):
    a = np.asarray(values, dtype=float)
    return {
        "third": float(a[2]),
        "last": float(a[-1]),
        "middle": a[2:6].tolist(),
        "every_second": a[::2].tolist(),
        "reversed": a[::-1].tolist(),
    }