try:
    n = int(input())
    if n < 0:
        raise ValueError("Number of entries must be non-negative")
except ValueError as e:
    print(f"Invalid input: {e}")
    exit(1)

try:
    percentages = list(map(int, input().split()))
except ValueError:
    print("Invalid input: expected space-separated integers")
    exit(1)

if len(percentages) < n:
    print(f"Error: expected {n} values but got {len(percentages)}")
    exit(1)

for i in range(n):
    print(percentages[i], end=" ")
