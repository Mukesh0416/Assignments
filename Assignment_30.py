try:
    n = int(input())
    if n <= 0:
        raise ValueError("Number of entries must be positive")
except ValueError as e:
    print(f"Invalid input: {e}")
    exit(1)

try:
    ranks = list(map(int, input().split()))
except ValueError:
    print("Invalid input: expected space-separated integers")
    exit(1)

if len(ranks) < n:
    print(f"Error: expected {n} ranks but got {len(ranks)}")
    exit(1)

sorted_rank = sorted(ranks)

diff = []

for i in range(n):
    if ranks[i] != sorted_rank[i]:
        diff.append(i)

if len(diff) == 0 or len(diff) == 2:
    print("yes")
else:
    print("no")
