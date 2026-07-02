from input_helpers import safe_int_input_bounded

n = safe_int_input_bounded()

Stocks = {}

violations = set()

for i in range(n):
    try:
        parts = input().split()
        if len(parts) != 2:
            raise SystemExit("Error: expected 'product change' format.")
        product = parts[0]
        change = int(parts[1])
    except (ValueError, EOFError):
        raise SystemExit("Error: invalid input format.")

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