def find_delayed_deliveries(deliveries, threshold=15):
    """Return indices of deliveries where actual - expected > threshold."""
    delayed = []
    for i, (expected, actual) in enumerate(deliveries):
        if actual - expected > threshold:
            delayed.append(i)
    return delayed


if __name__ == "__main__":
    n = int(input())
    deliveries = []
    for i in range(n):
        expected, actual = map(int, input().split())
        deliveries.append((expected, actual))
    delayed = find_delayed_deliveries(deliveries)
    if delayed:
        for i in delayed:
            print(i)
    else:
        print('No Delay')
