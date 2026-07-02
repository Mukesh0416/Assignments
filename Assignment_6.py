try:
    n = int(input())
    if n < 0:
        raise ValueError("Number of entries must be non-negative")
except ValueError as e:
    print(f"Invalid input: {e}")
    exit(1)

try:
    usage = list(map(int, input().split()))
except ValueError:
    print("Invalid input: expected space-separated integers")
    exit(1)

if len(usage) < n:
    print(f"Error: expected {n} usage values but got {len(usage)}")
    exit(1)

spikes = []

for i in range(3, n):
    avg_prev_3 = (usage[i-1] + usage[i-2] + usage[i-3]) / 3

    if usage[i] > 2 * avg_prev_3:
        spikes.append(i)

if spikes:
    print(*spikes)
else:
    print("no spikes")
