try:
    n, k, s = map(int, input().split())
    if n <= 0 or k <= 0:
        raise ValueError("n and k must be positive")
    if k > n:
        raise ValueError("window size k cannot exceed n")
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

window_sum = sum(arr[:k])
found = False

if window_sum > s:
    found = True
else:
    for i in range(k, n):
        window_sum = window_sum - arr[i - k] + arr[i]
        if window_sum > s:
            found = True
            break

print("YES" if found else "NO")
