try:
    n = int(input())  # enter the number of deliveries
    if n < 2:
        raise ValueError("Need at least 2 deliveries to find minimum difference")
except ValueError as e:
    print(f"Invalid input: {e}")
    exit(1)

try:
    a = list(map(int, input().split()))  # enter the delivery distance in KM
except ValueError:
    print("Invalid input: expected space-separated integers")
    exit(1)

if len(a) < n:
    print(f"Error: expected {n} distances but got {len(a)}")
    exit(1)

a.sort()
m = abs(a[1] - a[0])

for i in range(n - 1):
    if a[i + 1] - a[i] < m:
        m = a[i + 1] - a[i]

print(m)
