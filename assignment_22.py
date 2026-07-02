try:
    n = int(input())
    if n <= 0:
        raise ValueError("Number of entries must be positive")
except ValueError as e:
    print(f"Invalid input: {e}")
    exit(1)

try:
    traffic = list(map(int, input().split()))
except ValueError:
    print("Invalid input: expected space-separated integers")
    exit(1)

if len(traffic) < n:
    print(f"Error: expected {n} traffic values but got {len(traffic)}")
    exit(1)

max_len = 1
current_len = 1

for i in range(1, n):
    if traffic[i] > traffic[i-1]:
        current_len += 1
        max_len = max(max_len, current_len)
    else:
        current_len = 1

print(max_len)
