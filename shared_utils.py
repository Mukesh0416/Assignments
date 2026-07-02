"""Shared utility functions for assignments.

Consolidates recurring patterns:
- Input reading helpers
- Violation collection and reporting
- Moving-average spike detection
- Consecutive streak measurement
- Frequency-based threshold violation detection
"""

from collections import defaultdict


# ---------------------------------------------------------------------------
# Input helpers
# ---------------------------------------------------------------------------

def read_int():
    """Read a single integer from stdin."""
    return int(input())


def read_int_list():
    """Read a space-separated list of integers from stdin."""
    return list(map(int, input().split()))


# ---------------------------------------------------------------------------
# Violation reporting
# ---------------------------------------------------------------------------

def report_violations(violations, no_violation_msg="no violations", sort=False):
    """Print each violation on its own line, or *no_violation_msg* if empty.

    Args:
        violations: iterable of items to report.
        no_violation_msg: message printed when there are no violations.
        sort: if True, sort the violations before printing.
    """
    items = sorted(violations) if sort else list(violations)
    if items:
        for item in items:
            print(item)
    else:
        print(no_violation_msg)


# ---------------------------------------------------------------------------
# Spike / anomaly detection via moving average
# ---------------------------------------------------------------------------

def detect_spikes(data, window_size, multiplier=2):
    """Return indices where a value exceeds *multiplier* x the moving average.

    The moving average is computed over the preceding *window_size* elements.

    Args:
        data: list of numeric values.
        window_size: number of preceding elements to average.
        multiplier: spike threshold as a multiple of the average.

    Returns:
        list of integer indices where spikes were detected.
    """
    spikes = []
    for i in range(window_size, len(data)):
        avg = sum(data[i - window_size:i]) / window_size
        if data[i] > multiplier * avg:
            spikes.append(i)
    return spikes


# ---------------------------------------------------------------------------
# Consecutive streak helpers
# ---------------------------------------------------------------------------

def max_consecutive_streak(data, condition):
    """Length of the longest run of consecutive items satisfying *condition*.

    Args:
        data: iterable of items.
        condition: callable that takes one item and returns bool.

    Returns:
        int: length of the longest streak (0 if no item satisfies condition).
    """
    max_streak = 0
    current = 0
    for item in data:
        if condition(item):
            current += 1
            if current > max_streak:
                max_streak = current
        else:
            current = 0
    return max_streak


def max_increasing_streak(data):
    """Length of the longest strictly-increasing contiguous subsequence.

    Args:
        data: list of comparable items.

    Returns:
        int: length of the longest increasing run (at least 1 if data is
             non-empty).
    """
    if not data:
        return 0
    max_len = 1
    current = 1
    for i in range(1, len(data)):
        if data[i] > data[i - 1]:
            current += 1
            if current > max_len:
                max_len = current
        else:
            current = 1
    return max_len


# ---------------------------------------------------------------------------
# Frequency-based violation detection
# ---------------------------------------------------------------------------

def count_frequency_violations(records, key_fn, threshold):
    """Identify keys whose occurrence count exceeds *threshold*.

    Args:
        records: iterable of records.
        key_fn: callable that extracts a grouping key from each record.
        threshold: maximum allowed count per key.

    Returns:
        set of keys (as returned by *key_fn*) that exceeded *threshold*.
    """
    counts = defaultdict(int)
    for record in records:
        counts[key_fn(record)] += 1
    return {k for k, v in counts.items() if v > threshold}
