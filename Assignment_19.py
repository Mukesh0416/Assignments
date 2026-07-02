try:
    n = int(input())  # enter the number of deliveries
    if n < 0:
        raise ValueError("Number of deliveries must be non-negative")
except ValueError as e:
    print(f"Invalid input: {e}")
    exit(1)

delayed_del = []  # list where delayed orders will be saved

for i in range(n):  # iterating through the range of delivery orders
    try:
        expected, actual = map(int, input().split())
    except ValueError:
        print(f"Invalid input at delivery {i+1}: expected two integers separated by space")
        exit(1)

    if actual < 0 or expected < 0:
        print(f"Error at delivery {i+1}: time values cannot be negative")
        exit(1)

    if actual - expected > 15:
        delayed_del.append(i)

if delayed_del:
    for i in delayed_del:
        print(i)
else:
    print('No Delay')
