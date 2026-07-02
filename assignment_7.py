try:
    n = int(input())
    if n < 0:
        raise ValueError("Number of entries must be non-negative")
except ValueError as e:
    print(f"Invalid input: {e}")
    exit(1)

suspicious = []

for i in range(n):
    try:
        user_id, distance, time = map(int, input().split())
    except ValueError:
        print(f"Invalid input at entry {i+1}: expected three integers separated by space")
        exit(1)

    if time == 0:
        print(f"Error at entry {i+1}: time cannot be zero (division by zero)")
        exit(1)

    speed = distance / time

    if speed > 900:
        suspicious.append(user_id)

if suspicious:
    for user in suspicious:
        print(user)
else:
    print("no suspicious user")
