try:
    n = int(input())
    if n < 0:
        raise ValueError("Number of entries must be non-negative")
except ValueError as e:
    print(f"Invalid input: {e}")
    exit(1)

try:
    expenses = list(map(int, input().split()))
except ValueError:
    print("Invalid input: expected space-separated integers for expenses")
    exit(1)

if len(expenses) < n:
    print(f"Error: expected {n} expense values but got {len(expenses)}")
    exit(1)

try:
    Limit = int(input())
except ValueError:
    print("Invalid input: expected an integer for limit")
    exit(1)

max_streak = 0
current_streak = 0

for expense in expenses:
    if expense < Limit:
        current_streak += 1
        max_streak = max(max_streak, current_streak)
    else:
        current_streak = 0

print(max_streak)
