def max_streak_above_threshold(errors, threshold):
    """Find the longest consecutive streak of errors above the threshold."""
    max_streak = 0
    current_streak = 0
    for e in errors:
        if e > threshold:
            current_streak += 1
            max_streak = max(max_streak, current_streak)
        else:
            current_streak = 0
    return max_streak


if __name__ == "__main__":
    n = int(input())
    errors = list(map(int, input().split()))
    T = int(input())
    print(max_streak_above_threshold(errors, T))
