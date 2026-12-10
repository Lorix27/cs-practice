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

def change_vector(values):
    a = np.asarray(values, dtype=float).copy()
    a[2:5] = 99    # индексы 2, 3, 4
    a[::2] = -1    # индексы 0, 2, 4, ...
    return a.tolist()


def cap_above(values, limit):
    a = np.asarray(values, dtype=float).copy()
    a[a > limit] = limit
    return a.tolist()


def celsius_to_fahrenheit(values):
    a = np.asarray(values, dtype=float)
    return (a * 9 / 5 + 32).tolist()