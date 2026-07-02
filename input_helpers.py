"""Input validation helpers for assignment scripts.

Provides safe input parsing with error handling to prevent crashes
from malformed input, and bounds checking to prevent resource exhaustion.
"""

MAX_N = 10**6  # Maximum number of elements to prevent memory exhaustion


def safe_int_input(prompt=""):
    """Read an integer from stdin with error handling."""
    try:
        value = int(input(prompt))
    except (ValueError, EOFError):
        raise SystemExit("Error: expected an integer input.")
    return value


def safe_int_input_bounded(prompt="", lower=1, upper=MAX_N):
    """Read an integer from stdin with bounds checking."""
    value = safe_int_input(prompt)
    if value < lower or value > upper:
        raise SystemExit(
            f"Error: input {value} out of valid range [{lower}, {upper}]."
        )
    return value


def safe_int_list_input(expected_len=None):
    """Read a list of integers from stdin with error handling."""
    try:
        values = list(map(int, input().split()))
    except (ValueError, EOFError):
        raise SystemExit("Error: expected space-separated integers.")
    if expected_len is not None and len(values) != expected_len:
        raise SystemExit(
            f"Error: expected {expected_len} values, got {len(values)}."
        )
    return values


def safe_split_input(expected_parts=None):
    """Read space-separated integers from stdin with error handling."""
    try:
        parts = list(map(int, input().split()))
    except (ValueError, EOFError):
        raise SystemExit("Error: expected space-separated integers.")
    if expected_parts is not None and len(parts) != expected_parts:
        raise SystemExit(
            f"Error: expected {expected_parts} values, got {len(parts)}."
        )
    return parts
