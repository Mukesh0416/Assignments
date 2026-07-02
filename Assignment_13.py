try:
    n = int(input())
    if n < 0:
        raise ValueError("Number of transactions must be non-negative")
except ValueError as e:
    print(f"Invalid input: {e}")
    exit(1)

balance = 0

for i in range(n):
    try:
        balance += int(input())
    except ValueError:
        print(f"Invalid input at transaction {i+1}: expected an integer")
        exit(1)

print(balance)
