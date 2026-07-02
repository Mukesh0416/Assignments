def max_crowd(intervals):
    """Find the maximum number of overlapping intervals (people present)."""
    events = []
    for entry, exit_time in intervals:
        events.append((entry, 1))
        events.append((exit_time, -1))
    events.sort(key=lambda x: (x[0], -x[1]))

    current = 0
    max_crowd_count = 0
    for time, change in events:
        current += change
        max_crowd_count = max(max_crowd_count, current)
    return max_crowd_count


if __name__ == "__main__":
    n = int(input())
    intervals = []
    for i in range(n):
        entry, exit_time = map(int, input().split())
        intervals.append((entry, exit_time))
    print(max_crowd(intervals))
