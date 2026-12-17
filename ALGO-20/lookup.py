def linear_first(xs, key):
    """Scan left to right for the first matching index or return -1."""
    raise NotImplementedError


def lower_bound(xs, key):
    """Binary search sorted xs for the first index with value >= key, or len(xs)."""
    raise NotImplementedError


def upper_bound(xs, key):
    """Binary search sorted xs for the first index with value > key, or len(xs)."""
    raise NotImplementedError


def count_key(xs, key):
    """Use upper_bound minus lower_bound to count key in sorted xs."""
    raise NotImplementedError
