try:
    n = int(input())
    if n < 0:
        raise ValueError("Number of transactions must be non-negative")
except ValueError as e:
    print(f"Invalid input: {e}")
    exit(1)

try:
    transactions = list(map(int, input().split()))
except ValueError:
    print("Invalid input: expected space-separated integers")
    exit(1)

if len(transactions) < n:
    print(f"Error: expected {n} transactions but got {len(transactions)}")
    exit(1)

balance = 0
valid = True

for i in transactions:
    balance += i
    if balance < 0:
        valid = False
        break

print('YES' if valid else 'NO')
