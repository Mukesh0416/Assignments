try:
    n = int(input())
    if n < 0:
        raise ValueError("Number of entries must be non-negative")
except ValueError as e:
    print(f"Invalid input: {e}")
    exit(1)

events = []

for i in range(n):
    try:
        entry, exit_time = map(int, input().split())
    except ValueError:
        print(f"Invalid input at entry {i+1}: expected two integers separated by space")
        exit(1)

    if exit_time < entry:
        print(f"Error at entry {i+1}: exit time ({exit_time}) is before entry time ({entry})")
        exit(1)

    events.append((entry, 1))
    events.append((exit_time, -1))

events.sort(key=lambda x: (x[0], -x[1]))

current = 0
max_crowd = 0

for time, change in events:
    current += change
    max_crowd = max(max_crowd, current)

print(max_crowd)
