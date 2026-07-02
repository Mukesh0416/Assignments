from shared_utils import read_int, report_violations

n = read_int()

Stocks = {}
violations = set()

for i in range(n):
    product, change = input().split()
    change = int(change)

    if product not in Stocks:
        Stocks[product] = 0

    Stocks[product] += change

    if Stocks[product] < 0:
        violations.add(product)

report_violations(violations, no_violation_msg="no violations", sort=True)
