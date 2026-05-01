"""Tiny helpers for demo / review exercises."""


def average(values):
    """Return the arithmetic mean of ``values``."""
    return sum(values) / len(values)


def median(values):
    """Return the median of a sorted sequence."""
    n = len(values)
    mid = n // 2
    if n % 2 == 1:
        return values[mid]
    return (values[mid - 1] + values[mid]) / 2
