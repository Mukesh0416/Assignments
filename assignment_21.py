try:
    n = int(input())
    if n < 0:
        raise ValueError("Number of entries must be non-negative")
except ValueError as e:
    print(f"Invalid input: {e}")
    exit(1)

try:
    errors = list(map(int, input().split()))
except ValueError:
    print("Invalid input: expected space-separated integers")
    exit(1)

if len(errors) < n:
    print(f"Error: expected {n} values but got {len(errors)}")
    exit(1)

try:
    T = int(input())
except ValueError:
    print("Invalid input: expected an integer for threshold")
    exit(1)

max_streak = 0
current_streak = 0

for e in errors:
    if e > T:
        current_streak += 1
        max_streak = max(max_streak, current_streak)
    else:
        current_streak = 0

print(max_streak)
