try:
    n = int(input())
    if n < 0:
        raise ValueError("Number of entries must be non-negative")
except ValueError as e:
    print(f"Invalid input: {e}")
    exit(1)

Stocks = {}

violations = set()

for i in range(n):
    try:
        parts = input().split()
        if len(parts) != 2:
            raise ValueError("expected product name and change value")
        product = parts[0]
        change = int(parts[1])
    except ValueError as e:
        print(f"Invalid input at entry {i+1}: {e}")
        exit(1)

    if product not in Stocks:
        Stocks[product] = 0

    Stocks[product] += change

    if Stocks[product] < 0:
        violations.add(product)

if violations:
    for product in sorted(violations):
        print(product)
else:
    print('no violations')
