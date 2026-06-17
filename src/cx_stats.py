"""Small statistical helper functions."""


def sum_list(values):
    """Return the sum of the values in a list."""
    return sum(values)


def mean(values):
    """Return the arithmetic mean of the values in a list."""
    if not values:
        raise ValueError("mean requires at least one value")
    return sum_list(values) / len(values)


def min_max(values):
    """Return the minimum and maximum values as a tuple."""
    if not values:
        raise ValueError("min_max requires at least one value")
    return min(values), max(values)
