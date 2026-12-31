"""Exploratory Newcombe risk difference intervals from published group counts."""
from math import sqrt


def wilson(x, n):
    z = 1.96
    p = x / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return c - h, c + h


def difference(a, n, b, m):
    p, q = a / n, b / m
    l, u = wilson(a, n)
    v, t = wilson(b, m)
    d = p - q
    return d, d - sqrt((p - l)**2 + (t - q)**2), d + sqrt((u - p)**2 + (q - v)**2)


if __name__ == "__main__":
    for counts in [(19, 31, 11, 29), (19, 31, 6, 29), (36, 54, 29, 51)]:
        print(counts, tuple(round(v, 3) for v in difference(*counts)))
