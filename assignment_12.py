from collections import defaultdict

try:
    n = int(input())
    if n < 0:
        raise ValueError("Number of entries must be non-negative")
except ValueError as e:
    print(f"Invalid input: {e}")
    exit(1)

booking_count = defaultdict(int)

for i in range(n):
    try:
        user_id, hour = map(int, input().split())
    except ValueError:
        print(f"Invalid input at entry {i+1}: expected two integers separated by space")
        exit(1)

    booking_count[(user_id, hour)] += 1

violators = set()
for (user_id, hour), count in booking_count.items():
    if count > 3:
        violators.add(user_id)

if violators:
    print(*sorted(violators))
else:
    print('NO violations')
