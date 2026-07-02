try:
    n = int(input())
    if n < 0:
        raise ValueError("Number of entries must be non-negative")
except ValueError as e:
    print(f"Invalid input for number of entries: {e}")
    exit(1)

tot_time = 0

for i in range(n):
    try:
        j_time, l_time = map(int, input().split())
    except ValueError:
        print(f"Invalid input at entry {i+1}: expected two integers separated by space")
        exit(1)

    if l_time < j_time:
        print(f"Warning at entry {i+1}: leave time ({l_time}) is before join time ({j_time})")

    tot_time += (l_time - j_time)

print(tot_time)
