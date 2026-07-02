def find_stock_violations(changes):
    """Return sorted list of products whose stock goes negative."""
    stocks = {}
    violations = set()
    for product, change in changes:
        if product not in stocks:
            stocks[product] = 0
        stocks[product] += change
        if stocks[product] < 0:
            violations.add(product)
    return sorted(violations)


if __name__ == "__main__":
    n = int(input())
    changes = []
    for i in range(n):
        product, change = input().split()
        changes.append((product, int(change)))
    violations = find_stock_violations(changes)
    if violations:
        for product in violations:
            print(product)
    else:
        print('no violations')
