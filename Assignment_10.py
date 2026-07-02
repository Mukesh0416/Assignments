try:
    n = int(input())
    if n <= 0:
        raise ValueError("Number of calls must be positive")
except ValueError as e:
    print(f"Invalid input: {e}")
    exit(1)

try:
    calls = list(map(int, input().split()))
except ValueError:
    print("Invalid input: expected space-separated integers")
    exit(1)

if len(calls) < n:
    print(f"Error: expected {n} call durations but got {len(calls)}")
    exit(1)

calls.sort()

waiting_time = 0
total_wait = 0

for duration in calls:
    total_wait += waiting_time
    waiting_time += duration

print(total_wait // n)
