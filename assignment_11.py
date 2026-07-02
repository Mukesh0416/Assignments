try:
    n = int(input())
    if n < 0:
        raise ValueError("Number of entries must be non-negative")
except ValueError as e:
    print(f"Invalid input: {e}")
    exit(1)

try:
    steps = list(map(int, input().split()))
except ValueError:
    print("Invalid input: expected space-separated integers")
    exit(1)

if len(steps) < n:
    print(f"Error: expected {n} step values but got {len(steps)}")
    exit(1)

abnormal = []

for i in range(5, n):
    avg_prev_5 = sum(steps[i-5:i]) / 5
    if steps[i] > 2 * avg_prev_5:
        abnormal.append(i)

if abnormal:
    for idx in abnormal:
        print(idx)
else:
    print('no abnormal')
