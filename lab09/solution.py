import numpy as np


def make_hours():
    return np.array([0, 3, 6, 9, 12, 15, 18, 21]).tolist()


def vector_report(values):
    values = np.asarray(values, dtype=float)
    return {"third": float(values[2]), "last": float(values[-1]), "middle": values[2:6].tolist(), "every_second": values[::2].tolist(), "reversed": values[::-1].tolist()}


def change_vector(values):
    res = values.copy()
    res = np.asarray(res, dtype=float)
    res[2:5] = 99
    res[::2] = -1
    return res.tolist()


def cap_above(values, limit):
    arr = np.asarray(values, dtype=float).copy()
    arr[arr > limit] = limit
    return arr.tolist()


def celsius_to_fahrenheit(values):
    arr = np.asarray(values, dtype=float)
    return (arr*9/5 + 32).tolist()
