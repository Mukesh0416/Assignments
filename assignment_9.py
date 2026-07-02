try:
    n = int(input())
    if n < 0:
        raise ValueError("Number of entries must be non-negative")
except ValueError as e:
    print(f"Invalid input: {e}")
    exit(1)

request_count = {}

violations = set()

for i in range(n):
    try:
        user_id, minute = map(int, input().split())
    except ValueError:
        print(f"Invalid input at entry {i+1}: expected two integers separated by space")
        exit(1)

    key = (user_id, minute)
    request_count[key] = request_count.get(key, 0) + 1
    if request_count[key] > 3:
        violations.add(user_id)

if violations:
    for user_id in sorted(violations):
        print(user_id)
else:
    print('no violations')
