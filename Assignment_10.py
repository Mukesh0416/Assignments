def average_waiting_time(calls):
    """Calculate average waiting time when calls are served in sorted order."""
    calls = sorted(calls)
    waiting_time = 0
    total_wait = 0
    for duration in calls:
        total_wait += waiting_time
        waiting_time += duration
    return total_wait // len(calls)


if __name__ == "__main__":
    n = int(input())
    calls = list(map(int, input().split()))
    print(average_waiting_time(calls))
