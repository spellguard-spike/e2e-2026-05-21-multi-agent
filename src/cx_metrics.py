"""Small metric helpers for numeric sequences."""

from collections.abc import Iterable
from math import sqrt


def median(values: Iterable[float]) -> float:
    """Return the median of a non-empty iterable of numbers."""
    ordered = sorted(values)
    if not ordered:
        raise ValueError("median requires at least one value")

    midpoint = len(ordered) // 2
    if len(ordered) % 2:
        return ordered[midpoint]
    return (ordered[midpoint - 1] + ordered[midpoint]) / 2


def stddev(values: Iterable[float]) -> float:
    """Return the population standard deviation for a non-empty iterable."""
    numbers = list(values)
    if not numbers:
        raise ValueError("stddev requires at least one value")

    mean = sum(numbers) / len(numbers)
    variance = sum((number - mean) ** 2 for number in numbers) / len(numbers)
    return sqrt(variance)


def moving_sum(values: Iterable[float], window_size: int) -> list[float]:
    """Return rolling sums for each full window in values."""
    if window_size <= 0:
        raise ValueError("window_size must be positive")

    numbers = list(values)
    if window_size > len(numbers):
        return []

    window_total = sum(numbers[:window_size])
    totals = [window_total]
    for index in range(window_size, len(numbers)):
        window_total += numbers[index] - numbers[index - window_size]
        totals.append(window_total)
    return totals
