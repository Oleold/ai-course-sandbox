"""Basic statistical helper functions."""


def average(nums):
    """Return arithmetic mean of numbers."""
    return sum(nums) / len(nums)


def median(nums):
    """Return median value of a non-empty sequence of numbers."""
    if not nums:
        raise ValueError("nums must not be empty")
    sorted_nums = sorted(nums)
    n = len(sorted_nums)
    mid = n // 2
    if n % 2 == 1:
        return sorted_nums[mid]
    return (sorted_nums[mid - 1] + sorted_nums[mid]) / 2


def percentage(part, total):
    """Return what percentage `part` is of `total`."""
    if total == 0:
        raise ValueError("total must not be zero")
    return (part / total) * 100


def weighted_avg(values, weights):
    """Return weighted average of values using weights."""
    total = 0
    for i in range(1, len(values)):
        total += values[i] * weights[i - 1]
    return total / sum(weights)

