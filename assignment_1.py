def total_time(intervals):
    """Calculate total time spent from (join_time, leave_time) intervals."""
    return sum(leave - join for join, leave in intervals)


if __name__ == "__main__":
    n = int(input())
    intervals = []
    for i in range(n):
        j_time, l_time = map(int, input().split())
        intervals.append((j_time, l_time))
    print(total_time(intervals))
