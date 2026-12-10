import numpy as np


def make_table(rows, columns):
    return np.arange(rows * columns).reshape(rows, columns).tolist()


def rectangle(matrix, row_start, row_stop, column_start, column_stop):
    a = np.asarray(matrix)
    return a[row_start:row_stop, column_start:column_stop].tolist()


def replace_rectangle(matrix, row_start, row_stop, column_start, column_stop, value):
    a = np.asarray(matrix, dtype=float).copy()
    a[row_start:row_stop, column_start:column_stop] = value
    return a.tolist()


def matrix_vector_product(matrix, vector):
    return (np.asarray(matrix) @ np.asarray(vector)).tolist()