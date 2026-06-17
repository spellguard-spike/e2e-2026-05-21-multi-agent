"""Small statistical helpers."""

from typing import List


def mean(values: List[float]) -> float:
    """Return the arithmetic mean of a non-empty sequence."""
    if not values:
        raise ValueError("mean() requires at least one value")
    return sum(values) / len(values)


def variance(values: List[float]) -> float:
    """Return the population variance of a non-empty sequence."""
    if not values:
        raise ValueError("variance() requires at least one value")
    mu = mean(values)
    return sum((x - mu) ** 2 for x in values) / len(values)


def rolling_window_mean(values: List[float], window: int) -> List[float]:
    """Return the rolling mean over a sliding window of the given size."""
    if window <= 0:
        raise ValueError("window must be a positive integer")
    if window > len(values):
        return []
    return [
        mean(values[i:i + window])
        for i in range(len(values) - window + 1)
    ]
