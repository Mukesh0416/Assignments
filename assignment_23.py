try:
    n = int(input())
    if n <= 0:
        raise ValueError("Number of elements must be positive")
except ValueError as e:
    print(f"Invalid input: {e}")
    exit(1)

try:
    arr = list(map(int, input().split()))
except ValueError:
    print("Invalid input: expected space-separated integers")
    exit(1)

if len(arr) < n:
    print(f"Error: expected {n} values but got {len(arr)}")
    exit(1)

current_sum = max_sum = arr[0]

for i in range(1, n):
    current_sum = max(arr[i], current_sum + arr[i])
    max_sum = max(max_sum, current_sum)

print(max_sum)
